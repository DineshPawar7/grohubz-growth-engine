#!/usr/bin/env python3
"""Lint the skill itself: frontmatter, line budget, referenced files exist, relative links resolve."""
import os, re, sys
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); bad=0
s=open(os.path.join(root,"SKILL.md"),encoding="utf-8").read()
m=re.match(r"---\nname: ([a-z0-9-]+)\ndescription: (.+?)\n---\n",s,re.S)
if not m: print("ERROR: SKILL.md frontmatter invalid"); bad+=1
else:
    print("name:",m.group(1),"| description chars:",len(m.group(2)))
    if len(m.group(2))>1024: print("ERROR: description >1024 chars (some agents truncate/reject)"); bad+=1
    if m.group(1)!=os.path.basename(root): print("WARN: folder name differs from skill name (some agents require match)")
n=s.count("\n"); print("SKILL.md lines:",n); 
if n>500: print("WARN: SKILL.md >500 lines"); 
for f in sorted(set(re.findall(r"`((?:config|workflows|references|templates|scripts|memory|adapters)/[A-Za-z0-9_./-]+\.(?:md|py))`",s))):
    if not os.path.exists(os.path.join(root,f)): print("ERROR: SKILL.md references missing file",f); bad+=1
for dp,_,fs in os.walk(root):
    for f in fs:
        if f.endswith(".md"):
            t=open(os.path.join(dp,f),encoding="utf-8").read()
            for l in re.findall(r"\]\((?!http|#|mailto)([^)\s]+)\)",t):
                if not os.path.exists(os.path.normpath(os.path.join(dp,l.split('#')[0]))): print("ERROR: broken link",f,l); bad+=1
print("OK" if not bad else f"{bad} problem(s)"); sys.exit(1 if bad else 0)
