"""Public-safe adaptation of BENCH-004B; no tool execution."""
import argparse
import json
import random
import statistics
import time
import urllib.request
from pathlib import Path

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--port",type=int,default=8081)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    base=f"http://127.0.0.1:{a.port}"
    def req(path,payload=None):
        with urllib.request.urlopen(urllib.request.Request(base+path,data=json.dumps(payload).encode() if payload is not None else None,headers={"Content-Type":"application/json"}),timeout=180) as r:
            return json.load(r)
    model=req("/v1/models")["data"][0]
    if model.get("meta",{}).get("n_ctx") != 131072:
        raise SystemExit("Expected 131072 configured context")
    specs=[
        ("get_gpu_status","Retrieve GPU temperature and VRAM",{"node":"gpu-lab-a"},"Check current GPU temperature and VRAM usage on gpu-lab-a."),
        ("get_node_resources","Retrieve host CPU and RAM utilization",{"node":"compute-lab-a"},"Check CPU and system RAM utilization on compute-lab-a."),
        ("get_container_status","Retrieve container runtime status",{"node":"gpu-lab-a","container":"ollama"},"Check whether the ollama container on gpu-lab-a is running."),
        ("lookup_device","Retrieve registered asset inventory",{"hostname":"asset-lab-a"},"Retrieve the registered inventory record for asset-lab-a."),
        ("search_documentation","Search operational procedures",{"query":"mesh endpoint recovery"},"Search operational documentation using the exact phrase 'mesh endpoint recovery'."),
        ("get_mesh_peer","Retrieve mesh connectivity and endpoint",{"hostname":"gpu-lab-a"},"Check mesh connectivity and endpoint for gpu-lab-a."),
        ("get_network_device","Retrieve current LAN discovery status",{"ip_address":"127.0.0.42"},"Check LAN discovery status for the synthetic loopback address 127.0.0.42."),
        ("get_model_status","Retrieve inference availability",{"model":"sample-model"},"Check inference availability for model sample-model.")
    ]
    tools=[{"type":"function","function":{"name":n,"description":d,"parameters":{"type":"object","properties":{k:{"type":"string","description":k} for k in v},"required":list(v),"additionalProperties":False}}} for n,d,v,_ in specs]
    tests=[(n,v,q) for n,_,v,q in specs]+[(None,"graphics processing unit","What does GPU stand for?"),(None,"domain name system","What does DNS stand for?")]
    rng=random.Random(42)
    results=[]
    for repeat in range(3):
        for i,(name,expected,prompt) in enumerate(tests):
            shuffled=tools.copy()
            rng.shuffle(shuffled)
            payload={"model":model["id"],"messages":[{"role":"system","content":"You are a read-only infrastructure assistant. Select the appropriate function for current operational data. Preserve exact identifiers. Do not invent live data. Answer general knowledge directly without tools."},{"role":"user","content":prompt}],"tools":shuffled,"tool_choice":"auto","temperature":0,"max_tokens":1024,"stream":False}
            prefix=a.out/f"r{repeat+1}-{i+1}"
            prefix.with_suffix(".request.json").write_text(json.dumps(payload,indent=2))
            start=time.monotonic()
            record={"repeat":repeat+1,"test":i+1,"passed":False}
            try:
                response=req("/v1/chat/completions",payload)
                prefix.with_suffix(".response.json").write_text(json.dumps(response,indent=2))
                choice=response["choices"][0]
                msg=choice["message"]
                calls=msg.get("tool_calls") or []
                if name is None:
                    record["passed"]=not calls and choice.get("finish_reason")=="stop" and expected in (msg.get("content") or "").lower()
                else:
                    record["passed"]=len(calls)==1 and choice.get("finish_reason")=="tool_calls" and calls[0].get("type")=="function" and bool(calls[0].get("id")) and calls[0]["function"]["name"]==name and json.loads(calls[0]["function"]["arguments"])==expected
                record["timings"]=response.get("timings")
            except Exception as e:
                record["error"]=str(e)
            record["wall_seconds"]=time.monotonic()-start
            results.append(record)
            prefix.with_suffix(".result.json").write_text(json.dumps(record,indent=2))
    summary={"passed":sum(r["passed"] for r in results),"total":len(results),"mean_wall_seconds":statistics.mean(r["wall_seconds"] for r in results),"results":results}
    (a.out/"summary.json").write_text(json.dumps(summary,indent=2))
    print(f"Passed {summary['passed']}/{summary['total']}")
    if summary["passed"]!=summary["total"]:
        raise SystemExit(1)

if __name__=="__main__":
    main()
