import json, os, subprocess, time
os.environ["PATH"] = os.path.expanduser("~/.local/bin") + ":" + os.environ["PATH"]
def floo(*a, check=True):
    r = subprocess.run(["floo","--json","--org","floo-org",*a], capture_output=True, text=True)
    if check and r.returncode: raise RuntimeError(f"{a} rc={r.returncode} {r.stdout} {r.stderr}")
    return r
TASK = r'''
import json, os, time
t0=time.time()
from playwright.sync_api import sync_playwright
os.makedirs("/work/out", exist_ok=True)
html = "<html><head><title>Preset Check</title></head><body><h1 id='h'>agent computer ready</h1><p>" + "row "*200 + "</p></body></html>"
open("/work/out/page.html","w").write(html)
with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width":1280,"height":800})
    page.goto("file:///work/out/page.html")
    title = page.title()
    heading = page.inner_text("#h")
    page.screenshot(path="/work/out/shot.png")
    b.close()
print(json.dumps({"title":title,"heading":heading,"shot_bytes":os.path.getsize("/work/out/shot.png"),"inner_s":round(time.time()-t0,3)}))
'''
res={}
t0=time.perf_counter()
r=floo("sandboxes","create","--app","perceptron-comparisons-1220","--size","medium","--preset","browser","--keep-warm","0","--timeout","900")
d=json.loads(r.stdout); sb=d["data"]["id"] if "data" in d else d["id"]
res["create_s"]=round(time.perf_counter()-t0,3); res["sandbox_id"]=sb
try:
    t0=time.perf_counter(); r=floo("sandboxes","exec",sb,"--","python3","-c",TASK)
    res["first_exec_wall_s"]=round(time.perf_counter()-t0,3); res["first_stdout"]=r.stdout.strip()[-500:]
    t0=time.perf_counter(); r=floo("sandboxes","exec",sb,"--","python3","-c",TASK)
    res["second_exec_wall_s"]=round(time.perf_counter()-t0,3); res["second_stdout"]=r.stdout.strip()[-500:]
    r=floo("sandboxes","ls",sb,"/work/out"); res["ls_out"]=r.stdout.strip()[-500:]
finally:
    floo("sandboxes","terminate",sb,"--yes-i-know-this-destroys-data",check=False)
print(json.dumps(res,indent=2)); json.dump(res,open("results.json","w"),indent=2)
