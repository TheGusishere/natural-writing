<h1 align="center">
  <img src="docs/images/natural-writing.webp" width="740" alt="Natural Writing">
</h1>

<p align="center">
  <a href="#install"><strong>Install</strong></a> ·
  <a href="#how-to-use-it">Usage</a> ·
  <a href="#before-and-after">Examples</a> ·
  <a href="#benchmarks">Benchmarks</a>
</p>

**For anyone who’s read an AI rewrite and thought, “I didn’t say that.”**

Ask for a shorter message and you might get this edit.

> I can cover Saturday ~~if you take my Friday shift.~~

You just saved six words and picked up an extra shift.

**Shorten the message. Keep the deal.** [Watch the 22-second example](https://raw.githubusercontent.com/TheGusishere/natural-writing/main/docs/natural-writing-demo.mp4)

Natural Writing is a skill for **Claude Code, Codex, and GitHub Copilot CLI**. It cuts stock AI phrasing and checks that your facts, voice, and promises survive the edit.

## Install

[Prefer a plugin?](#install-as-a-plugin) Choose one method to avoid duplicate skills.

Paste this into your agent.

```text
Install the GitHub skill
TheGusishere/natural-writing
in this project only.
```

Or run this in your project with [Node.js 22.20+](https://nodejs.org/).

```sh
npx skills add TheGusishere/natural-writing
```

Choose project scope if prompted. Start a new session in that project.

- **Claude Code** · `/natural-writing`
- **Codex** · `$natural-writing`
- **Copilot CLI** · Ask it to load `natural-writing`.

[Try in chat](docs/install.md#try-in-chat) · [Manual install](docs/install.md#without-nodejs) · [Troubleshooting](docs/install.md#check-that-it-loaded)

### Install as a plugin

These commands add this repository as a marketplace and install Natural Writing for your user account.

**Claude Code** · Run these in your terminal.

```sh
claude plugin marketplace add TheGusishere/natural-writing
claude plugin install natural-writing@gus-writing
```

**Codex CLI** · Run these in your terminal.

```sh
codex plugin marketplace add TheGusishere/natural-writing
codex plugin add natural-writing@gus-writing
```

Start a fresh session. In Claude Code, type `/natural-writing:natural-writing`. In Codex, open `/skills` and select Natural Writing. [Verify or remove the plugin](docs/install.md#plugin-installation).

## How to use it

Copy a prompt into your agent and compare the result with the example below it.

### Edit a draft

```text
Shorten this text for work.
Give me just the message.

Just a heads-up that I can
cover Saturday if you take
my Friday shift.
```

> I can cover Saturday if you take my Friday shift.

This cuts “Just a heads-up that” and keeps the trade. [See what the local checker flags.](docs/checker.md#check-a-missing-condition)

### Write from notes

```text
Draft a text for my client.
The shoot is still at 5.
Meet at the stage door
on 8th instead of the
box office.
Keep it under 20 words.
```

> See you at 5! Let’s meet at the stage door on 8th instead of the box office.

### Check a claim

```text
Run a Meaning Check.
Can I support this claim?

15 of 24 survey respondents
preferred Mondays.

I wrote “Most members
prefer Mondays.”
```

> “Most members” extends the result to the whole group. The survey supports “15 of 24 respondents preferred Mondays.”

## Before and after

**A release note**

<img src="docs/images/release-note.svg" width="640" alt="Before, 19 words. We’re excited to announce that you can now download a full month of invoices in a single CSV file. After, 10 words. You can now download a month’s invoices in one CSV.">

**A text to a friend**

> Just wanted to let you know that I made it home in one piece. The lasagna did not.

I made it home in one piece. The lasagna did not.

**A project update**

> We’re currently anticipating that we’ll be in a position to give you a repair estimate by Tuesday.

We expect to have a repair estimate for you by Tuesday.

<details>
<summary><strong>What if the original already works?</strong></summary>

> Te guardé un plato. Está en el horno.

Keep both sentences. Someone saved you a plate and told you where to find it.

</details>

## Which one sounds like you?

“Make it sound more like me” is hard to explain. Sometimes it’s easier to pick a sentence.

```text
Invite my brother for soup
at 7. His green bowl is
still here. Write two texts.
Change only which detail
comes first. Let me choose
before you explain.
```

**A.** Soup at 7? Your green bowl’s still here.

**B.** Your green bowl’s still here. Soup at 7?

Pick either, mix them, or reject both. The skill waits for your choice before explaining the difference.

<details>
<summary><strong>Would your friends guess your pick?</strong></summary>

Try this [blind voice test](skills/natural-writing/references/choices.md#would-my-friends-know) with five fictional messages.

```text
Use five new situations.
Write two texts for each.
Let me pick in private.
Shuffle the options for a
friend. Hide my picks until
I share their guesses.
Then score the game.
```

You decide what to share. The score just counts how often your friend guessed your pick.

</details>

If a preference sticks, you can carry it across apps with a [Voice Passport](skills/natural-writing/references/passport.md). You approve each rule and where it applies. No profile is required.

## What it catches

- **A promise you didn’t make.** “We’re aiming for Friday” becomes “We’ll deliver Friday.” Ask for a [Meaning Check](skills/natural-writing/SKILL.md#meaning-check).
- **A quote that got polished.** Use [Keep This Line](skills/natural-writing/SKILL.md#keep-this-line) to preserve the exact words and punctuation, even if the grammar looks odd.
- **A booking that sounds confirmed.** Give [First Reader](skills/natural-writing/SKILL.md#first-reader) just the email in a fresh session. Ask what’s booked, what’s on hold, and who needs to reply.
- **A word limit missed on the last edit.** Run the [local checker](docs/checker.md) on the final text. It also checks exact phrases and line breaks.

## Benchmarks

We tested two versions of Natural Writing on the same 90 synthetic briefs in GitHub Copilot CLI. Two AI reviewers scored the drafts. A draft counted as usable if both judged it ready or a minor edit away.

| Version | Usable | Points |
| --- | ---: | ---: |
| **Current** | **80 / 90** | **627 / 720** |
| Earlier | 71 / 90 | 543 / 720 |

Four drafts in the current version missed a mechanical requirement. Six more passed the mechanical checks and still needed work. One edit turned the date of a weather update into the date of the event.

These are AI ratings from one hosted setup. We haven’t measured human preference.

[See the exact versions, head-to-head results, and scoring method](docs/evaluation.md).

## What’s inside

- [Writing instructions](skills/natural-writing/SKILL.md) for editing, drafting, and reviewing.
- [Local tools](skills/natural-writing/scripts) for exact quotes, word counts, line breaks, and changes in meaning worth reviewing.
- [Offline tests](tests/test_install.py) for the installer and checker.

Your agent supplies the model. No extra API key or saved profile is required. The Python tools run locally. Your chat follows your provider’s data policy.

## Did it get an edit wrong?

[Show us the sentence](https://github.com/TheGusishere/natural-writing/issues/new?title=An%20edit%20changed%20a%20detail&body=Use%20a%20fictional%20example.%20Omit%20names%20and%20private%20details.%0A%0A%23%23%20Draft%0A%0A%23%23%20What%20I%20asked%20for%0A%0A%23%23%20What%20I%20got%0A%0A%23%23%20What%20should%20have%20stayed%0A%0A%23%23%20App%20and%20model%20%28if%20known%29%0A). Use a fictional example. Include your request, what came back, and the words you’d put back in.

[Install](#install) · [Privacy](skills/natural-writing/PRIVACY.md) · [Credits and notices](skills/natural-writing/THIRD_PARTY_NOTICES.md) · [MIT license](LICENSE)
