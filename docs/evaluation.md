# How well did Natural Writing hold up?

**80 of 90 drafts** were ready to use or needed only a minor edit, according to both AI reviewers. The most useful lesson came from the other ten. Six met every mechanical requirement and still needed real work.

> One brief gave the date of a weather update. The draft made it sound as though the event itself was happening that day. A word counter can’t tell those dates apart.

We tested Natural Writing `1.5.1+delivery.2` against our earlier `1.5.1` and two other writing skills. Each got the same 90 synthetic briefs in GitHub Copilot CLI.

## How the four versions compared

The two other projects [informed this skill’s editing workflows](../skills/natural-writing/THIRD_PARTY_NOTICES.md). The links in the table identify the exact versions we tested. The scores are from our own evaluation.

| Skill | Usable / 90 | Points / 720 |
| --- | ---: | ---: |
| **Natural Writing** | **80** | **627** |
| [Slopbuster](https://github.com/gabelul/slopbuster/tree/8215cbfc9723a52696fb493bd66059663b43c750) | 75 | 600 |
| [No AI Slop](https://github.com/petergyang/no-ai-slop/tree/000650b156983f5159695b441477f4e63b25dc85) | 74 | 590 |
| Earlier 1.5.1 | 71 | 543 |

## Where the lead changed

<img src="images/briefs.svg" width="576" alt="First 62 briefs, out of 496 points. Slopbuster 437, No AI Slop 426, Natural Writing 424. Unseen 28, out of 224. Natural Writing 203, No AI Slop 164, Slopbuster 163.">

Each bar starts at zero and shows the share of available points in that group. The underlined score is the highest. We calculated No AI Slop’s first score by subtracting 164 from its total of 590.

- Slopbuster led Natural Writing by **13 points** on the first 62 briefs.
- Natural Writing led Slopbuster by **40 points** on the 28 unseen briefs. We froze this revision before seeing those briefs. They emphasized quotations, exact lines, and word limits.

If you often need a sentence kept word for word, the second group is especially relevant. Neither group tells us which version your audience would prefer.

## Where the ten drafts fell short

| Drafts | What happened | What to check in your own work |
| ---: | --- | --- |
| 4 | Missed a required phrase, line placement, or length constraint. | Run the [delivery checker](checker.md) on the exact text you’ll send. |
| 6 | Passed those checks but needed a substantive edit. | Read the source and the draft side by side. Does each date, number, and promise still belong to the right thing? |

Try that second check yourself. Suppose a brief says, “If rain looks likely, I’ll decide by noon tomorrow whether to move indoors.” An edit says, “If it rains tomorrow, we’ll move indoors.”

<details>
<summary><strong>What changed in this example?</strong></summary>

Tomorrow was the deadline for a decision. The edit treats it as the event date, drops noon, and makes the move automatic. A closer edit is “If rain looks likely, I’ll decide by noon tomorrow whether we’re moving indoors.”

We wrote this example to illustrate the kind of mistake we saw.

</details>

## Did the agent actually use the checker?

The 90-brief comparison allowed skill loading only. We checked the returned text separately. In a **different experiment** we connected the checker and ran 16 sessions with one brief each.

- The agent called the checker in **12 of 16** sessions.
- In **10 of those 12** calls, the submitted text and constraints matched the final answer and brief exactly.
- One call omitted part of a protected quotation. A punctuation error slipped through.

For a critical quote, compare the final words and punctuation with the source, even when the tool reports a pass.

## How we scored the drafts

Two AI reviewers independently scored each distinct draft that passed the mechanical checks. They couldn’t see which skill produced it. A missed mechanical requirement scored zero.

| Points per reviewer | Meaning |
| ---: | --- |
| 4 | Ready to use |
| 3 | Needs a minor edit |
| 2 | Needs a meaningful repair |
| 1 | Needs a rewrite |
| 0 | Material error or failed requirement |

A draft counted as usable only when **both** reviewers gave it at least 3. Two 4s on each of 90 briefs would total 720 points. A 4 and a 2 earn six points together but still miss the usable threshold.

## What this test leaves open

- **One hosted setup.** Copilot CLI 1.0.114 in Auto mode reported `gpt-6-luna` for every scored batch. The CLI confirmed named skill calls. We couldn’t inspect the model’s full input. Claude Code’s install layout was tested offline. There are no hosted Claude scores here.
- **One set of writing tasks.** Up to four briefs shared a request. We reused the original competing drafts in later masked comparisons. We changed writing guidance and checker instructions together, so we can’t isolate their individual effects.
- **AI ratings.** We didn’t survey readers or measure how often authors chose to send a draft. The scores say nothing about authorship or AI detection.

## What you can verify locally

From a checkout, run the offline installation and checker tests with Python 3.

```sh
python3 -B -m unittest discover -s tests -v
```

These tests cover the installed files and checker behavior. They don’t rerun the hosted comparison. For a quick test of your own, choose a draft you’re allowed to share, mark one line to preserve, and compare the edit with the original before you read the agent’s explanation.

[Try Natural Writing](../README.md#install) · [See the checker catch a mistake](checker.md#direct-check) · [Read the writing instructions](../skills/natural-writing/SKILL.md)
