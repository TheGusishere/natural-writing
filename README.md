# Natural Writing

An editing skill for Claude Code, Codex, and Copilot CLI. Keep the line only you would send.

<picture>
  <source media="(max-width: 600px)" srcset="docs/images/keep-this-line-mobile.svg">
  <img src="docs/images/keep-this-line.svg" width="100%" alt="A marked-up thank-you note. Cut “I just wanted to send a quick note.” Keep “Thanks for covering my shift yesterday. I owe you a very good sandwich.”">
</picture>

<a name="install"></a>**Install** in your project with [Node.js 22.20+](https://nodejs.org/).

```sh
npx skills add TheGusishere/natural-writing
```

[Manual install](docs/install.md#without-nodejs) · [Try in chat](#try-the-sandwich-test) · [Test results](docs/evaluation.md)

Choose your agent and project scope if prompted. **Open a new session** in that project. [Check that it loaded](docs/install.md#check-that-it-loaded).

- In **Claude Code**, type `/natural-writing`.
- In **Codex**, type `$natural-writing`.
- In **Copilot CLI**, ask to load `natural-writing` and look for a successful skill call.

<details>
<summary><strong>Ask your agent to install it for you</strong></summary>

If your agent can work with project files, paste this request.

```text
Install TheGusishere/natural-writing
from GitHub in this project only.
Show me the destination first.
Leave any existing copy alone.
Tell me how to use it here.
```

</details>

## Try the sandwich test

Paste the note below into your agent. **Using a regular chat?** First paste the [core instructions](skills/natural-writing/SKILL.md), starting at the “Natural Writing” heading. You can try the edit without installing the extra files or checker.

```text
Tighten this note to a coworker.
Keep the last sentence exactly.
Give me just the text.

I just wanted to send a quick note.
Thanks for covering my shift yesterday.
I owe you a very good sandwich.
```

**One good edit**

> Thanks for covering my shift yesterday. I owe you a very good sandwich.

If the sandwich turns into “I really appreciate your help,” the edit missed the point.

## Would you send it?

Your client wants to know when their photos will be ready. You’re **aiming for Friday** if they pick their favorites by Wednesday. Which message can you send?

**A.** I’ll have your gallery ready Friday if you pick your favorites by Wednesday.

**B.** I’m aiming to have your gallery ready Friday if you pick your favorites by Wednesday.

<details>
<summary><strong>Which one promises Friday?</strong></summary>

**B** keeps the estimate. In A, “I’ll have” turns Friday into a guarantee. You could check every date in that message and still miss the change.

Try a [Meaning Check](skills/natural-writing/references/meaning.md) on your next edit.

> Compare my draft with the source. Quote anything that changes who’s responsible, how certain we are, or what has to happen first. Show me the smallest fix.

</details>

## What else can it do?

Draft from a brief, edit a paragraph, or flag a problem without rewriting anything. You can protect an exact quote, a citation, or everything outside one sentence.

| Writing task | Try asking |
| --- | --- |
| A report | “15 of 24 respondents chose Monday. My draft says most members did. Which claim can I make?” |
| A booking email | “Read ‘I can hold Thursday once you confirm’ as a new customer. Is Thursday booked yet? What would you do next?” |
| A note in Spanish | “Acorta esto para mi hermana. Conserva ‘te guardé un plato’ tal cual. Quería avisarte que te guardé un plato por si llegas tarde.” |
| A post that sounds a little off | “Give me two openings with the same facts. Change just how we start. Let me choose before you explain.” |

**Want a fresh reader?** Give a new session just the draft. Ask [First Reader](skills/natural-writing/SKILL.md#first-reader) what the recipient would think you promised. Compare that reading with your brief.

**Want it to sound more like you?** Share an edit you liked and one you rejected. Ask for [two versions of a fresh sentence](skills/natural-writing/references/choices.md). Mix them or reject both. An optional [Voice Passport](skills/natural-writing/references/passport.md) lets you reuse just the preferences you approve, by language and context.

## How did it do?

**80 of 90 drafts** were ready to send or a minor edit away, up from **71** with the previous version. Two AI reviewers had to agree that a draft met that bar. We used synthetic briefs and one model in Copilot CLI. We haven’t measured human preference.

The useful part is [what went wrong on the other ten](docs/evaluation.md#where-the-ten-drafts-fell-short). Six met every mechanical requirement and still needed work.

For a hard word limit, an exact quote, or a line that must stand alone, use the [optional local checker](docs/checker.md). A draft can pass every rule and still get the story wrong.

## Did it cut your best line?

[Report a bad edit](https://github.com/TheGusishere/natural-writing/issues/new?title=An%20edit%20changed%20a%20detail&body=Use%20a%20fictional%20example.%20Omit%20names%20and%20private%20details.%0A%0A%23%23%20Draft%0A%0A%23%23%20What%20I%20asked%20for%0A%0A%23%23%20What%20I%20got%0A%0A%23%23%20What%20should%20have%20stayed%0A%0A%23%23%20App%20and%20model%20%28if%20known%29%0A) with a fictional draft, the instruction, the result, and the line you’d restore. Leave out real names and client details.

Your agent supplies the model. There’s no extra API key. The checker runs locally. Your provider’s data policy still applies to chat. [Privacy](skills/natural-writing/PRIVACY.md)

[Install](#install) · [Full evaluation](docs/evaluation.md) · [Credits and third-party notices](skills/natural-writing/THIRD_PARTY_NOTICES.md) · [MIT license](LICENSE)
