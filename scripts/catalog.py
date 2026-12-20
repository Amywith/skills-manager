"""Local inventory only. Never sends data or changes installed skills."""
import collections, hashlib, json, re, os
from pathlib import Path

home = Path.home()
base = Path(os.getenv("CODEX_HOME", home/".codex"))
out = base/"skill-catalog"
out.mkdir(parents=True,exist_ok=True)
def read(name):
    p = out/name
    return json.loads(p.read_text(encoding="utf8")) if p.exists() else {}
labels = read("labels.json")
previous = read("inventory.json")
groups = collections.defaultdict(list)
names = collections.defaultdict(list)
copies = collections.defaultdict(list)
current = {}
roots = [(base/"skills","Codex"),(home/".agents/skills","Agents"),(base/"skills/.system","系统")]
for root,source in roots:
    for entry in sorted(root.glob("*/SKILL.md")):
        folder = entry.parent
        if folder.name.startswith("."): continue
        raw = entry.read_text(encoding="utf8")
        match = re.search(r"^name:\s*(\S+)",raw,re.M)
        name = match[1].strip(chr(34)+chr(39)) if match else folder.name
        key = source+"/"+folder.name
        label = labels.get(key,{})
        group = "系统" if source=="系统" else label.get("group","待分类")
        digest = hashlib.sha256()
        for p in sorted(folder.rglob("*")):
            rel = p.relative_to(folder)
            if any(i.startswith(".") or i in ("__pycache__","node_modules",".venv") for i in rel.parts): continue
            if p.is_symlink() or not p.is_file() or p.suffix==".pyc": continue
            digest.update(str(rel).encode()+b"\0")
            digest.update(hashlib.sha256(p.read_bytes()).digest())
        sha = digest.hexdigest()
        current[key] = dict(name=name,sha256=sha,path=str(entry),group=group)
        names[name].append(key)
        copies[sha].append(key)
        state = "新增" if key not in previous else ("已变更" if previous[key]["sha256"]!=sha else "未变")
        repo = label.get("repo")
        link = f"[{repo}](https://github.com/{repo})" if repo else "—"
        title = label.get("title",name)
        groups[group].append(f"| [{title}]({entry.as_uri()}) | `${name}` | {source} | {link} | {state} |")
lines = ["# 本地技能清单","",f"用户目录 {len(current)-len(groups['系统'])} 项 · 系统目录 {len(groups['系统'])} 项。变化相对上次本地扫描，仓库链接来自本地配置。",""]
for group in sorted(groups,key=lambda g:(g=="系统",g)):
    lines += ["## "+group,"","| 打开规则 | 调用名 | 来源 | 对应仓库 | 本地变化 |","|---|---|---|---|---|",*groups[group],""]
for title,data in [("同名技能",names),("相同内容",copies)]:
    rows = ["、".join(v) for v in data.values() if len(v)>1]
    lines += ["## "+title,"",*(rows or ["无"]),""]
lines += ["## 本次未找到的旧条目","",*(sorted(previous.keys()-current.keys()) or ["无"])]
for filename,body in [("index.md","\n".join(lines)),("inventory.json",json.dumps(current,ensure_ascii=False,indent=2))]:
    tmp = out/(filename+".tmp")
    tmp.write_text(body,encoding="utf8")
    tmp.replace(out/filename)
print(out/"index.md",len(current),"entries")
