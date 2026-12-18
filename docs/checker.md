# Connect the local checker

The command-line checker and the optional MCP server use the same Python code. Both run locally using the standard library. The installer does not register a server or change permissions.

## Direct check

The last line of a ticket email needs to stand on its own. This draft gets the words right and the layout wrong. Run this in a macOS or Linux shell from the root of a checkout.

**Installed the skill in your project?** Replace `skills/natural-writing/` in the commands with the folder your installer printed, such as `.agents/skills/natural-writing/`, `.claude/skills/natural-writing/`, or `.github/skills/natural-writing/`. Run the commands from that project.

```sh
python3 -B skills/natural-writing/scripts/delivery.py <<'JSON'
{
  "candidate": "Doors open at six. Bring your pass.",
  "max_words": 12,
  "standalone": ["Bring your pass."]
}
JSON
```

The checker exits with code 1. Its suggested preview reads

```text
Doors open at six.
Bring your pass.
```

It leaves your draft untouched. Review the suggestion, replace the space before “Bring” with `\n` in the JSON string, and run it again. The corrected seven-word draft returns

```json
{"words": 7, "issues": [], "semantic_review_required": true}
```

Exit code 0 means the supplied rules passed. Code 1 means there’s an issue to review. Code 2 means the input was invalid. If the doors actually open at seven, this check will still pass. Confirm the facts separately.

## Protect an exact quote

Pass one JSON object on standard input. Include the punctuation and quotation marks you want to preserve.

```sh
python3 -B skills/natural-writing/scripts/delivery.py <<'JSON'
{
  "candidate": "Nora said, “Keep the map.”\nMeet at the pier.",
  "min_words": 6,
  "max_words": 14,
  "required": ["“Keep the map.”"],
  "standalone": ["Meet at the pier."]
}
JSON
```

Only `candidate` is mandatory. Words are separated by whitespace. Use `required` for exact phrases. A standalone line must occur exactly once. Use a real JSON newline escape inside the candidate. Review a suggested layout change before using it. A clean result cannot verify permission, factual accuracy or a writer’s intent.

## Check a missing condition

In the [opening example](../README.md), a six-word cut turns a shift swap into an offer to work Saturday. You can catch that change without calling a model. From a checkout, pass both versions to `meaning.py`.

```sh
python3 -B skills/natural-writing/scripts/meaning.py <<'JSON'
{
  "source": "I can cover Saturday if you take my Friday shift.",
  "candidate": "I can cover Saturday."
}
JSON
```

The helper flags three changes.

- `perspective` flags the missing “you” and “my.”
- `time_or_units` flags the missing Friday.
- `conditions` flags the missing “if” clause. That’s the part that makes this a trade.

Now change only the candidate to `I can cover Saturday if you take my Friday shift.` and rerun the command.

```json
{"semantic_review_required": true, "findings": []}
```

The helper compares text patterns. It can miss a change in who’s covering which shift. Read the two sentences side by side before sending. A valid comparison exits with code 0 even when there are findings. The [meaning review guide](../skills/natural-writing/references/meaning.md) explains how to protect a specific phrase or line.

## Optional MCP tool

Register a local stdio server named `delivery` in your agent’s MCP settings. Replace both paths below with absolute paths on your machine. Point the second path at the installed skill. Enable only `check_delivery` on this server.

```json
{
  "mcpServers": {
    "delivery": {
      "command": "/absolute/path/to/python3",
      "args": ["-B", "/absolute/path/to/natural-writing/scripts/delivery_stdio.py"]
    }
  }
}
```

For a single Copilot CLI session on macOS or Linux, run these commands from your project. Set `skill` to the installed folder. For a manual Copilot install, use `.github/skills/natural-writing` instead.

```sh
skill=".agents/skills/natural-writing"
config=$(python3 - "$skill" <<'PYTHON'
import json, pathlib, sys
server = (pathlib.Path(sys.argv[1]) / "scripts/delivery_stdio.py").resolve(strict=True)
print(json.dumps({"mcpServers": {"delivery": {
    "type": "local",
    "command": sys.executable,
    "args": ["-B", str(server)],
    "tools": ["check_delivery"]
}}}))
PYTHON
) && copilot --additional-mcp-config "$config"
```

Ask your agent to load Natural Writing and check a draft. Inspect the tool call. Does the candidate match the actual final answer? Does the protected text match the original brief? If either changed, run the direct check again.

[Installation paths](install.md) · [What happened when we tested the checker](evaluation.md#did-the-agent-actually-use-the-checker) · [Back to Natural Writing](../README.md)
