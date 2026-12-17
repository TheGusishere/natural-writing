"""Exact edits on JSON via stdin. Never reads or overwrites a source document."""
import hashlib
import json
import sys


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def apply(text, edits, protected=(), expected=None):
    if not isinstance(text, str) or not isinstance(edits, list):
        raise ValueError('Expected text and a list of edits')
    if expected is not None and expected != digest(text):
        raise ValueError('Source changed')
    if not isinstance(protected, (list, tuple)):
        raise ValueError('Expected a list of protected literals')
    spans = []
    for literal in protected:
        if not isinstance(literal, str) or not literal or literal not in text:
            raise ValueError('Missing protected text')
        pos = text.find(literal)
        while pos >= 0:
            spans.append((pos, pos + len(literal)))
            pos = text.find(literal, pos + 1)
    changes = []
    for row in edits:
        if not isinstance(row, dict) or set(row) != {'old', 'new'}:
            raise ValueError('Expected old and new')
        old, new = row['old'], row['new']
        if not isinstance(old, str) or not old or not isinstance(new, str):
            raise ValueError('Invalid span')
        start = text.find(old)
        if start < 0 or text.find(old, start+1) >= 0:
            raise ValueError('Choose one unique source span')
        end = start + len(old)
        if any(start < b and a < end for a,b in spans):
            raise ValueError('Protected span touched')
        changes.append((start, end, new))
    result = ''
    cursor = 0
    inverse = []
    for start,end,new in sorted(changes):
        if start < cursor:
            raise ValueError('Overlapping edits')
        result += text[cursor:start]
        inverse.append([len(result), len(result)+len(new), text[start:end]])
        result += new
        cursor = end
    result += text[cursor:]
    if any(text.count(s) != result.count(s) for s in protected):
        raise ValueError('Protected literal count changed')
    return dict(text=result, before=digest(text), after=digest(result), inverse=inverse)


def undo(text, before, after, inverse):
    if digest(text) != after:
        raise ValueError('Edited text changed')
    for start,end,old in reversed(inverse):
        text = text[:start]+old+text[end:]
    if digest(text) != before:
        raise ValueError('Original could not be verified')
    return dict(text=text)


if __name__ == '__main__':
    data = json.load(sys.stdin)
    print(json.dumps(undo(**data) if sys.argv[1:] == ['--undo'] else apply(**data), ensure_ascii=False))
