#!/usr/bin/env python3
"""Copy the kids' learning games from the private game folder into this public site,
removing personal names. Run after every update, then commit and push."""
import re,sys
SRC='/home/claude/games'
JOBS=[('stormfacts/index.html','storm-facts/index.html',[("Zeke's Chasers","Storm Chasers"),("ZEKE'S CHASERS","STORM CHASERS")]),
      ('energydetective/index.html','energy-detective/index.html',[("name:'Aria'","name:'Detective'"),("||'Aria'","||'Detective'")])]
BANNED=re.compile(r"\b(Zeke|Aria|Theo|Danette|Opara|McRoberts|McDonald|Katy)\b")
K='/home/claude/kids-learning/'
for src,dst,subs in JOBS:
  s=open(f'{SRC}/{src}').read()
  for a,b in subs:
    assert a in s,(src,a); s=s.replace(a,b)
  # ignore aria- attributes
  left=[m.group(0) for m in BANNED.finditer(s) if not s[m.end():m.end()+1]=='-']
  if left: sys.exit(f'personal names left in {src}: {set(left)}')
  open(K+dst,'w').write(s); print('ok',dst)
