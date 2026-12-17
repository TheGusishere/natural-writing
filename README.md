# Natural Writing

An editing skill for people who like their own voice. Give it a draft, tell it who will read it, and name the details it has to keep.

> **Draft**
> We’re excited to announce that we’re currently targeting Friday for the gallery delivery, pending your final selections by Wednesday.
>
> **Edit**
> If you pick your favorites by Wednesday, we’re aiming to have your gallery ready Friday.

“We’re aiming” matters. The photographer gave a target date. A smoother edit that says “I’ll deliver Friday” would turn it into a promise.

## Install

Run this from your project and choose your agent in the installer.

```sh
npx skills add TheGusishere/natural-writing --skill natural-writing
```

Prefer a manual install? Copy the entire [natural-writing folder](skills/natural-writing) into one project location.

| App | Destination |
| --- | --- |
| Claude Code | `.claude/skills/natural-writing/` |
| GitHub Copilot CLI | `.github/skills/natural-writing/` |
| Codex | `.agents/skills/natural-writing/` |

Or use the included Python installer from a checkout. Replace the path with an existing project. Omit `--apply` to preview. The installer leaves different existing copies untouched.

```sh
python3 scripts/install_skill.py --project /path/to/project --host copilot --apply
```

Use `--host claude` or `--host codex` for the other layouts. Start a new session after installation.

## Try it

In Claude Code, start with `/natural-writing`. In Codex, use `$natural-writing`. In Copilot CLI, ask it to load the `natural-writing` skill and look for the successful skill call. Then try one of these prompts.

**Keep my voice**

> Tighten this text for a friend. Keep “I owe you a very good sandwich.” Give me only the text.
>
> I just wanted to take a moment to say thanks for covering my shift yesterday. I owe you a very good sandwich.

**Check a claim**

> The source says 15 of 24 people who responded preferred Mondays. My draft says “Most members prefer Mondays.” Run a Meaning Check and show me the smallest correction.

**Find a possible misunderstanding**

> Read this as a first-time customer. What would you think was already booked? “I can hold Thursday afternoon once you confirm.” Tell me which words led you there.

## Check the final draft

The writing instructions work without a profile or extra API key. Your agent supplies the model. An optional Python checker catches word limits, changed phrases and misplaced lines.

```sh
python3 -B skills/natural-writing/scripts/delivery.py <<'JSON'
{"candidate":"Doors open at six. Bring your pass.","max_words":12,"standalone":["Bring your pass."]}
JSON
```

The checker suggests a line break before “Bring your pass.” It leaves the draft alone. Exit code 1 means there’s something to fix. Check the revised text again. Exit code 0 means the supplied rules passed. Exit code 2 means the input was invalid.

For in-session checking, see [Connect the local checker](docs/checker.md). A model can skip a tool or leave out a constraint. For a critical quote, compare against the source yourself.

## How we tested it

The [evaluation notes](docs/evaluation.md) cover 90 synthetic writing briefs, competing skills, the role of AI reviewers and cases where the skill got the facts wrong. Run the offline project installation and checker tests with Python 3.

```sh
python3 -B -m unittest discover -s tests -v
```

## Privacy and credits

[Privacy](skills/natural-writing/PRIVACY.md) · [MIT license](LICENSE) · [Third-party notices](skills/natural-writing/THIRD_PARTY_NOTICES.md)

Credit to [No AI Slop](https://github.com/petergyang/no-ai-slop) and [Slopbuster](https://github.com/gabelul/slopbuster) for the editing workflows that informed this project. If you report an issue, use a fictional example and include the original constraint and the sentence that changed.
