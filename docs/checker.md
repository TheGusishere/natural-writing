# Connect the local checker

The command-line checker and the optional MCP server use the same Python code. Both run locally using the standard library. The installer does not register a server or change permissions.

## Direct check

From the root of this repository, pass one JSON object on standard input.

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

Only `candidate` is mandatory. Words are separated by whitespace. Put a protected quote in `required` with its punctuation and quotation marks. A standalone line must occur exactly once. Use a real JSON newline escape inside the candidate. Review a suggested layout change before using it. A clean result cannot verify permission, factual accuracy or a writer’s intent.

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

For a single Copilot CLI session on macOS or Linux, run this from a project with the skill installed in `.github/skills`.

```sh
copilot --additional-mcp-config "$(python3 -c 'import json, pathlib, sys; print(json.dumps({"mcpServers":{"delivery":{"type":"local","command":sys.executable,"args":["-B",str(pathlib.Path(".github/skills/natural-writing/scripts/delivery_stdio.py").resolve())],"tools":["check_delivery"]}}}))')"
```

Ask your agent to load Natural Writing and check a draft. Inspect the tool call. Does the candidate match the actual final answer? Does the protected text match the original brief? If either changed, run the direct check again.
