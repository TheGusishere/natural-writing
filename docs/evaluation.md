# Evaluation notes

The published skill uses the writing instructions and checker from `1.5.1+delivery.2`. The comparison used GitHub Copilot CLI 1.0.114. Copilot Auto reported `gpt-6-luna` for every scored comparison batch. Claude Code’s installation layout was tested offline. We have no hosted Claude results.

## What the scores measure

Each entry received the same 90 synthetic briefs. Two masked AI readers independently rated each distinct passing answer from 0 to 4. The rubric gave 4 to ready copy, 3 to a minor edit, 2 to a meaningful repair, 1 to a rewrite and 0 to a material error. Missing a required phrase, standalone line or word limit also earned zero. A draft counted as usable when both readers awarded at least 3.

| Version | Points out of 720 | Usable drafts out of 90 |
| --- | ---: | ---: |
| Natural Writing 1.5.1+delivery.2 | 627 | 80 |
| [Slopbuster](https://github.com/gabelul/slopbuster/tree/8215cbfc9723a52696fb493bd66059663b43c750) | 600 | 75 |
| [No AI Slop](https://github.com/petergyang/no-ai-slop/tree/000650b156983f5159695b441477f4e63b25dc85) | 590 | 74 |
| Natural Writing 1.5.1 | 543 | 71 |

**The result depends on the task mix.** Slopbuster led on the earlier 62 briefs, 437 to 424. The other 28 were unseen when this revision was frozen and emphasized quotations, exact lines and word limits. Natural Writing scored 203 of 224 on those briefs, No AI Slop 164 and Slopbuster 163.

## Where it failed

Four Natural Writing drafts missed mechanical requirements. Another six passed those requirements but needed substantive edits. For example, an update about possible rain became a claim that the event would happen that day. The source gave the date of the update only.

The comparison allowed only skill loading during generation. The checker ran separately on the returned drafts. In a different set of 16 single-brief sessions with the checker connected, the agent called it 12 times. Ten calls matched the final text and constraints exactly. One missed part of a protected quotation and allowed a punctuation error.

## Limits

These are internal AI ratings. No audience survey was conducted. The CLI confirmed successful named skill calls. The hosted model’s full input was unavailable. Up to four briefs shared a request, and the original competing drafts were retained for later masked comparisons. Changes to the writing guidance and checker instructions were tested together. The local tests in this repository verify installation and tool behavior. They do not reproduce the hosted study.
