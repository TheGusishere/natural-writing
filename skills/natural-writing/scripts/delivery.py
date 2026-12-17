"""Read a JSON object from stdin. Exit 1 on unmet constraints, 2 on invalid input."""
import json
import sys


def check(candidate, min_words=0, max_words=None, required=None, standalone=None):
    if not isinstance(candidate, str) or type(min_words) is not int or min_words < 0:
        raise ValueError("Supply text and a nonnegative minimum")
    if max_words is not None and (type(max_words) is not int or max_words < min_words):
        raise ValueError("Invalid maximum")
    for group in (required, standalone):
        if group is not None and (not isinstance(group, list) or any(
            not isinstance(x, str) or not x.strip() or x.splitlines() != [x] for x in group
        )):
            raise ValueError("Expected a list of nonempty single-line strings")
    words = len(candidate.split())
    issues = []
    if not words:
        issues.append("empty")
    if words < min_words:
        issues.append(f"add at least {min_words - words} words")
    if max_words is not None and words > max_words:
        issues.append(f"cut at least {words - max_words} words")
    for index, text in enumerate(required or [], 1):
        if text not in candidate:
            issues.append(f"restore exact phrase {index}")
    for index, text in enumerate(standalone or [], 1):
        if candidate.count(text) != 1 or candidate.splitlines().count(text) != 1:
            issues.append(f"place exact line {index} once on its own line")
    return dict(words=words, issues=issues, semantic_review_required=True)


def preview(candidate, **constraints):
    """Propose line breaks only where one ordinary space separates intact text."""
    before = check(candidate, **constraints)
    proposal = candidate
    for line in constraints.get("standalone") or []:
        if proposal.count(line) != 1 or line in proposal.splitlines():
            continue
        left, right = proposal.split(line, 1)
        if left and not left.endswith(("\n", " ")):
            continue
        if right and not right.startswith(("\n", " ")):
            continue
        if left.endswith(" "):
            left = left[:-1] + "\n"
        if right.startswith(" "):
            right = "\n" + right[1:]
        proposal = left + line + right
    after = check(proposal, **constraints)
    if (proposal.split() == candidate.split() and
            set(after["issues"]) < set(before["issues"])):
        before.update(preview=proposal, remaining=after["issues"])
    return before


if __name__ == "__main__":
    try:
        result = preview(**json.load(sys.stdin))
    except (TypeError, ValueError, RecursionError):
        print(json.dumps({"error": "Invalid constraint request"}))
        sys.exit(2)
    print(json.dumps(result))
    sys.exit(int(bool(result["issues"])))
