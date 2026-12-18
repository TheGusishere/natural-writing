# Install Natural Writing

Choose a project skill or a user-level plugin. Both load the same writing instructions and use your agent’s model. Python is optional.

## With the skills CLI

In the folder where you write, run this with [Node.js 22.20 or later and npm](https://nodejs.org/) installed.

```sh
npx skills add TheGusishere/natural-writing
```

If you’d like to name the app up front, append one of these [agent options](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

- **[Claude Code](https://code.claude.com/docs/en/skills)** uses `-a claude-code`. Start with `/natural-writing`.
- **[Codex](https://developers.openai.com/codex/skills/)** uses `-a codex`. Type `$natural-writing` or select it from `/skills`.
- **[GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)** uses `-a github-copilot`. Ask it to load `natural-writing` and look for the successful skill call.

Choose project scope if prompted. Review where the installer will write before confirming. The CLI can use the shared `.agents/skills/` directory for Codex and Copilot. A linked folder is normal if you choose symlinks.

## Plugin installation

Follow the [plugin commands](../README.md#install-as-a-plugin) for your app. The marketplace is maintained in this repository. You can inspect its [Claude](../.claude-plugin/marketplace.json) and [Codex](../.agents/plugins/marketplace.json) entries before installing.

Open a new session in a folder without a project copy. Check for the plugin’s own skill so you know which copy loaded.

- **Claude Code** · Run `claude plugin details natural-writing@gus-writing` in a terminal. Look for one skill named `natural-writing`. In the session, type `/natural-writing:natural-writing` and try the [shift swap](../README.md#edit-a-draft).
- **Codex** · Run `codex plugin list --marketplace gus-writing --json` in a terminal. Look for `natural-writing@gus-writing` with `enabled` set to true. In the session, open `/skills` and look for `natural-writing:natural-writing`.

If an app doesn’t recognize the plugin commands, use the [project install](#with-the-skills-cli). Installing the plugin leaves the optional checker server disabled.

To uninstall, run only the pair for your app. The second command removes this marketplace from your account on this device.

**Claude Code**

```sh
claude plugin uninstall natural-writing@gus-writing
claude plugin marketplace remove gus-writing
```

**Codex**

```sh
codex plugin remove natural-writing@gus-writing
codex plugin marketplace remove gus-writing
```

## Try in chat

You can try the editing instructions in a regular chat without installing anything. Open [SKILL.md](../skills/natural-writing/SKILL.md) and copy from the “Natural Writing” heading to the end. Paste that into your chat followed by [one of the example prompts](../README.md#how-to-use-it).

This gives the model the core instructions. Install the full folder to make the reference guides and Python tools available. Your chat provider’s data policy still applies.

## Without Node.js

[Download the repository](https://github.com/TheGusishere/natural-writing/archive/refs/heads/main.zip) and unzip it, or use an existing checkout. Copy the **whole** [natural-writing folder](../skills/natural-writing) into your project. Keep the references and scripts beside `SKILL.md`. If you already have a copy, compare it before replacing anything.

- **Claude Code** uses `.claude/skills/natural-writing/`.
- **Codex** uses `.agents/skills/natural-writing/`.
- **GitHub Copilot CLI** can use `.github/skills/natural-writing/`.

For another app that reads Agent Skills, copy that same folder to the project location its documentation specifies.

### Preview a copy with Python

From the unzipped repository or checkout, replace the example path with an existing project directory. Use `--host claude`, `--host codex`, or `--host copilot`.

```sh
python3 scripts/install_skill.py --project "/path/to/project" --host copilot
```

Check the destination, then repeat the command with `--apply`. The bundled installer refuses to overwrite a different copy. It does not change your agent’s permissions or register a tool server.

## Check that it loaded

1. Open a fresh session in the project where you installed the skill. Look for `natural-writing` in the skill picker or a successful load in the session.
2. Try the [shift swap](../README.md#edit-a-draft). Check that Saturday still depends on your coworker taking Friday. A good rewrite alone doesn’t prove the skill loaded.
3. If it’s missing, check the destination the installer printed. The file should be `natural-writing/SKILL.md` inside the skills directory. Watch for an extra nested `natural-writing` folder. Check that project skills are enabled in your app.

## Remove a project install

If you used the [skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-remove), run this in the same project and review the selected destinations before confirming.

```sh
npx skills remove natural-writing
```

If you copied the folder yourself or used the Python installer, move just that project’s `natural-writing` folder outside the skills directory. Save local edits first. Restart the agent.

[Try another example](../README.md#before-and-after) · [Set up the optional checker](checker.md) · [Privacy](../skills/natural-writing/PRIVACY.md)
