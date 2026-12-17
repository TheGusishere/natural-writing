# Meaning review

Use the local helper to locate material worth reading closely. The result always requires a semantic review, even with an empty findings list. Every claim still needs a side-by-side comparison.

## Local helper

From the Natural Writing skill folder, run `python3 -B scripts/meaning.py` with one JSON object on standard input. Supply the original as `source`, the proposed text as `candidate`, and optional `protected_lines` and `protected_spans` lists.

```json
{
  "source": "Hold for Jo.\nSee [hours](https://example.org/hours).",
  "candidate": "Hold for Jo.\nSee [hours](https://example.org/hours-new).",
  "protected_lines": ["Hold for Jo."],
  "protected_spans": ["https://example.org/hours"]
}
```

The caller chooses the protections. Use lines for complete fixed lines and spans for exact quotations, URLs, commands, and other literals. Include the quotation marks when they must stay exact. Comparisons preserve case, spaces, punctuation, and Unicode spelling. Line-ending separators are outside a line check. A bare, lowercase-scheme HTTP(S) URL in the span list is checked as a whole URL, so a longer path or added query does not count as keeping it. This scanner handles common prose and Markdown boundaries. For unusual URL punctuation, protect the complete containing literal or line, then verify the exact URL manually.

Each list compares source and candidate occurrence counts and relative order within that list. Listed values must be unique. A selected value absent from the source is a finding even if it is also absent from the candidate. Once counts match, the order check can compare all selected occurrences. It does not check absolute positions or order across the two lists. A quote embedded within other words can still match an exact span. Use a complete line when surrounding wording matters.

Standard output is a JSON object with `semantic_review_required: true` and a `findings` list. The example reports a `protected_spans_count` finding with index `1`, source count `1`, and candidate count `0`. Protection indices refer to one-based positions in the corresponding input list. Order findings show the two list indices at the first divergence among entries whose counts match. Invalid requests return a JSON error and exit with code 2.

Other codes indicate differences in ordered surface markers. Their one-based `source_line` and `candidate_line` point to the first difference in each marker sequence. A null line means there is no corresponding marker at that position. The helper flags differences in first- and second-person markers, digit strings, some negations, modals and commitment words, time expressions and number-unit pairs, and some conditions and attributions. It does not decide whether a signal is a real change, whether commitment increased, or which claim a marker modifies. It can miss paraphrases, spelled-out quantities, aliases, implied subjects, swapped roles, and changed claims with identical markers. Dates, versions, and numbers embedded in other text can raise the same advisory signals. The command neither reads nor writes files, makes no network calls, and omits draft text and matched excerpts from its output. Keep input and output within the authorized host.

## Manual review, with or without Python

1. Put the source and draft side by side. Mark the complete fixed lines and exact spans the user selected. Check spaces, capitalization, quotation marks and URL boundaries. Count every occurrence in each text, then check their relative order.
2. Read the source claim by claim. In the draft, find the same actor, action, quantity and unit, time, attribution, negation, degree of certainty, and condition. Check that each value still belongs to the same claim. For example, a limit of 40 seats must stay linked to the correct room, even if both room limits still appear.
3. Read from the draft back to the source. Check that every new-looking assertion, stronger promise, attributed claim, or altered deadline has support. Keep uncertainty, conditions and approval gates intact. Flag any ambiguity you cannot resolve, even if the helper returned no signals.

## Who owes whom what?

Read an offer, a request or a favor from both sides. Match the speaker, recipient, action, existing arrangement, proposed change and fallback. “Can I pick you up?” and “Can you pick me up?” use nearly identical words and reverse the job. The perspective signal compares ordered pronouns. It can flag ordinary word order changes and miss a swap of names or an implicit subject. Check the actual roles yourself.

## Check the delivered length

When a limit matters, add a `limits` object. For example, `{"source":"The door is open.","candidate":"Come in.","limits":{"min_words":2,"max_words":4,"max_characters":18}}`. The helper returns measured counts and lists each violated bound. It also accepts `min_characters`. All four bounds are optional nonnegative integers. Words are whitespace-separated. Characters are Unicode code points, including spaces, punctuation and line breaks. A platform may use its own character weights. Check the exact final copy after the last edit and use the platform’s own counting rule when specified.

## Leftover text from a writing tool

A changed `role_label` can indicate a line containing only “assistant” or “asistente”. A changed `template_marker` can indicate an unfilled name, date or similar field. Check whether the author intends a template. Leave the wording intact when it belongs in the source. In a finished message, write around a missing name. Never guess one. These checks cover a small set of common forms and cannot tell whether a value is true.
