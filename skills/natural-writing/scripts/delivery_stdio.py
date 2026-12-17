"""Optional local MCP adapter. Reads JSON-RPC from stdin and never edits the draft."""
import json
import sys
from delivery import preview

NAME="check_delivery"
SCHEMA={"type":"object","required":["candidate"],"additionalProperties":False,
    "properties":{"candidate":{"type":"string"},
                  "min_words":{"type":"integer","minimum":0},
                  "max_words":{"type":"integer","minimum":0},
                  "required":{"type":"array","items":{"type":"string"}},
                  "standalone":{"type":"array","items":{"type":"string"}}}}

def respond(m):
    method=m.get("method")
    params=m.get("params") or {}
    if method=="initialize":
        return {"protocolVersion":params.get("protocolVersion","2025-06-18"),
            "capabilities":{"tools":{}},"serverInfo":{"name":"delivery","version":"1.0.0"}}
    if method=="ping":return {}
    if method=="tools/list":
        return {"tools":[{"name":NAME,"description":"Check one final draft against explicit word limits, required phrases and standalone lines. Returns issues and optional layout preview. Does not edit or store text.","inputSchema":SCHEMA,"annotations":{"readOnlyHint":True,"openWorldHint":False}}]}
    if method=="tools/call" and params.get("name")==NAME:
        try:
            result=preview(**params["arguments"])
            return {"content":[{"type":"text","text":json.dumps(result,ensure_ascii=False)}]}
        except (KeyError,TypeError,ValueError):
            return {"isError":True,"content":[{"type":"text","text":"Invalid draft or constraints"}]}
    raise LookupError

if __name__=="__main__":
    for line in sys.stdin:
        try:
            m=json.loads(line)
            if not isinstance(m,dict) or "id" not in m:continue
            out={"jsonrpc":"2.0","id":m["id"]}
            try:out["result"]=respond(m)
            except LookupError:out["error"]={"code":-32601,"message":"Unknown method"}
            except (ValueError,TypeError,AttributeError):out["error"]={"code":-32602,"message":"Invalid parameters"}
            print(json.dumps(out),flush=True)
        except (ValueError,RecursionError):
            print('{"jsonrpc":"2.0","id":null,"error":{"code":-32700,"message":"Parse error"}}',flush=True)
