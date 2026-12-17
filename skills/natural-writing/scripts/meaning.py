"""Read-only meaning review prompts for English and Spanish drafts."""
import json
import re
import sys
from collections import Counter


NUMBER = r'[+−-]?\d+(?:[.,:/-]\d+)*'
WORD = r'[^\W\d_]+'
UNITS = (
    r'%|°\s*[cf]|km|cm|mm|m²|m³|m|kg|mg|ml|g|l|lbs?|oz|ft|mi|mph|'
    r'millas?|metros?|kilómetros?|grams?|lit(?:er|re|ro)s?|'
    r'seconds?|segundos?|minutes?|minutos?|hours?|horas?|days?|días?|'
    r'weeks?|semanas?|months?|mes(?:es)?|years?|años?'
)
TIME = (
    r'a\.?[ \t]?m\.|p\.?[ \t]?m\.|noon|midnight|mediodía|medianoche|today|tomorrow|'
    r'yesterday|hoy|mañana|ayer|monday|tuesday|wednesday|thursday|friday|'
    r'saturday|sunday|lunes|martes|miércoles|jueves|viernes|sábado|domingo|'
    r'(?:in|until|before|after|by)\s+may|january|february|march|april|june|july|'
    r'august|september|october|november|december|enero|febrero|marzo|abril|mayo|'
    r'junio|julio|agosto|septiembre|octubre|noviembre|diciembre'
)
PATTERNS = {
    'template_marker': re.compile(
        r"\[(?:(?:first|last|your|recipient(?:['’]s)?|friend(?:['’]s)?|full|tu|su)[ _-]+)?"
        r"(?:name|friend|guest|nombre|amig[oa]|fecha|date|address|dirección|company)\](?![(\[])"
        r"|\{\{[ \t]*(?:first[_ ]?name|last[_ ]?name|name|nombre|date|fecha)[ \t]*\}\}",re.I
    ),
    'role_label': re.compile(r"^[ \t]*(?:assistant|asistente)[ \t]*:?[ \t]*$",re.I),
    'perspective': re.compile(
        r'\b(?:I|me|my|mine|we|us|our|ours|you|your|yours|yo|tú|usted|ustedes|'
        r'vos|nosotros|nosotras|mi|mis|te|ti|tu|tus|nos|nuestro|nuestra)\b', re.I
    ),
    'numbers': re.compile(rf'(?<!\d){NUMBER}(?!\d)'),
    'polarity': re.compile(
        r"\b(?:no|not|never|neither|nor|none|without|cannot|nunca|jamás|ni|ningún|"
        r"ningun[oa]s?|sin)\b|\b\w+n['’]t\b", re.I
    ),
    'modality_or_commitment': re.compile(
        r'\b(?:might|may|could|can|would|should|must|will|shall|required|promises?|'
        r'intends?|scheduled|planned|guarantees?|expects?|confirmed|'
        r'needs?\s+to|has\s+to|have\s+to|going\s+to|'
        r'quizás?|tal\s+vez|pued[eo]n?|podr[ií]a(?:n|mos)?|'
        r'deb[eo]n?|deber[ií]a(?:n|mos)?|promet[eo]n?|garantizan?|'
        r'confirmad[oa]s?|previst[oa]s?|hay\s+que|tienen?\s+que)\b'
        r"|\b\w+['’]ll\b", re.I
    ),
    'time_or_units': re.compile(
        rf'(?<!\w)(?:{NUMBER}\s*(?:{UNITS})|[$€£]\s*{NUMBER}|{TIME})(?!\w)', re.I
    ),
    'conditions': re.compile(
        rf'\b(?:if|unless|only\s+when|subject\s+to|provided\s+that|'
        rf'depends?\s+on|si|salvo\s+que|a\s+menos\s+que|siempre\s+que|'
        rf'sujeto\s+a|depende\s+de)\b(?:[ \t]+{WORD}){{0,4}}', re.I
    ),
    'attribution': re.compile(
        rf'\b(?:according\s+to|según)\s+{WORD}(?:\s+{WORD}){{0,2}}|'
        rf'\b{WORD}\s+(?:said|says?|reported|reports?|wrote|estimated|confirmed|dijo|dice|'
        rf'informó|escribió|estimó|confirmó)\b', re.I
    ),
}
URL = re.compile(r"""(?<![\w/])https?://[^\s<>"'“”‘’]+""")


def url_literals(text):
    for match in URL.finditer(text):
        url = match.group().rstrip('.,;:!?')
        for opening, closing in [('(', ')'), ('[', ']'), ('{', '}')]:
            excess = url.count(closing) - url.count(opening)
            if excess > 0:
                trailing = len(url) - len(url.rstrip(closing))
                removed = min(excess, trailing)
                if removed:
                    url = url[:-removed]
        yield match.start(), url


def protected_indices(text, literals, whole_lines):
    lookup = {literal: index for index, literal in enumerate(literals, 1)}
    if whole_lines:
        return [lookup[line] for line in text.splitlines() if line in lookup]

    matches = [(position, lookup[url]) for position, url in url_literals(text) if url in lookup]
    for literal, index in lookup.items():
        if literal.startswith(('http://', 'https://')):
            continue
        position = text.find(literal)
        while position >= 0:
            matches.append((position, index))
            position = text.find(literal, position + 1)
    return [index for _, index in sorted(matches)]


def protected_findings(source, candidate, literals, whole_lines):
    label = 'protected_lines' if whole_lines else 'protected_spans'
    if not isinstance(literals, (list, tuple)) or any(
        not isinstance(item, str) or not item or (whole_lines and item.splitlines() != [item])
        for item in literals
    ):
        raise ValueError(f'Invalid {label}')
    if len(set(literals)) != len(literals):
        raise ValueError(f'Duplicate entries in {label}')
    if not literals:
        return []

    before = protected_indices(source, literals, whole_lines)
    after = protected_indices(candidate, literals, whole_lines)
    before_counts = Counter(before)
    after_counts = Counter(after)
    findings = []
    for index in range(1, len(literals) + 1):
        if not before_counts[index] or before_counts[index] != after_counts[index]:
            findings.append({
                'code': f'{label}_count',
                'index': index,
                'source_count': before_counts[index],
                'candidate_count': after_counts[index],
            })

    comparable = {
        index for index in before_counts if before_counts[index] == after_counts[index]
    }
    before_order = [index for index in before if index in comparable]
    after_order = [index for index in after if index in comparable]
    for old, new in zip(before_order, after_order):
        if old != new:
            findings.append({'code': f'{label}_order', 'source_index': old, 'candidate_index': new})
            break
    return findings


def markers(pattern, text):
    return [
        (' '.join(match.group().casefold().replace('’', "'").split()), line_number)
        for line_number, line in enumerate(text.splitlines(), 1)
        for match in pattern.finditer(line)
    ]


def marker_finding(code, before, after):
    for index in range(max(len(before), len(after))):
        old_value, old_line = before[index] if index < len(before) else (None, None)
        new_value, new_line = after[index] if index < len(after) else (None, None)
        if old_value != new_value:
            return {'code': code, 'source_line': old_line, 'candidate_line': new_line}
    return None


ABSENT = object()


def check_limits(candidate, limits):
    fields = ('min_words','max_words','min_characters','max_characters')
    if not isinstance(limits, dict) or not set(limits).issubset(fields):
        raise ValueError('Expected min/max words or characters')
    if any(type(n) is not int or n < 0 for n in limits.values()):
        raise ValueError('Limits must be nonnegative whole numbers')
    measured = {'words':len(candidate.split()), 'characters':len(candidate)}
    issues = []
    for unit, actual in measured.items():
        lo, hi = 'min_'+unit, 'max_'+unit
        if lo in limits and hi in limits and limits[lo] > limits[hi]:
            raise ValueError('Minimum exceeds maximum')
        for key in (lo, hi):
            if key in limits and (actual < limits[key] if key == lo else actual > limits[key]):
                issues.append({'code':key,'limit':limits[key],'actual':actual})
    return measured, issues


def review(source, candidate, protected_lines=(), protected_spans=(), limits=ABSENT):
    if not isinstance(source, str) or not isinstance(candidate, str):
        raise ValueError('Expected source and candidate text')
    findings = protected_findings(source, candidate, protected_lines, whole_lines=True)
    findings.extend(protected_findings(source, candidate, protected_spans, whole_lines=False))
    for code, pattern in PATTERNS.items():
        finding = marker_finding(code, markers(pattern, source), markers(pattern, candidate))
        if finding is not None:
            findings.append(finding)
    result = {'semantic_review_required': True, 'findings': findings}
    if limits is not ABSENT:
        result['measured'], issues = check_limits(candidate, limits)
        findings.extend(issues)
    return result


def main():
    try:
        data = json.load(sys.stdin)
    except (ValueError, RecursionError):
        print(json.dumps({'error': 'Expected a JSON request'}))
        return 2
    try:
        required = {'source', 'candidate'}
        allowed = required | {'protected_lines', 'protected_spans', 'limits'}
        if not isinstance(data, dict) or not required <= data.keys() <= allowed:
            raise ValueError('Expected source, candidate, and optional protection lists')
        result = review(**data)
    except ValueError as error:
        print(json.dumps({'error': str(error)}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == '__main__':
    sys.exit(main())
