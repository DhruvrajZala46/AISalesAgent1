# cta3.py NAME NUM -> NAME_cta.json: same Short + a big curiosity pointer (topic line, secret tapes, white "button", big arrow) in the last 3.5 s
import json,sys
n,num=sys.argv[1],sys.argv[2]
BOYS=("What she said about her boys","is on her secret tapes…"); GEN=("Diana secretly recorded tapes","about her real life…")
COPY={"48":("She said even more","on her secret tapes…"),"53":("What she said about that night","is on her secret tapes…"),
"49":("What she said about Camilla","is on her secret tapes…"),"65":("She secretly recorded tapes","about her marriage…"),
"66":("What was she thinking?","It's on her secret tapes…"),"55":("She said much more","on her secret tapes…"),
"56":GEN,"57":GEN,"61":GEN,"59":("What she felt that night","is on her secret tapes…"),
"67":("What she felt in that marriage","is on her secret tapes…"),"60":("Before this, she secretly","recorded tapes about it all…"),
"62":BOYS,"63":BOYS,"64":BOYS,"68":BOYS}
S=json.load(open(n+".json")); tot=round(sum(g["dur"] for g in S["segs"]),3)
end=[t for t in S["texts"] if min(t["b"],tot)>=tot-0.3]
bottom=max([t["y"]+int(t.get("size",78)*1.15) for t in end] or [0])
y=1150 if min([t["y"] for t in end] or [9999])<700 else 290
a=round(tot-3.5,2); l1,l2=COPY[num]
sz=lambda s: 68 if len(s)<=26 else 62
S["texts"]+=[{"text":l1,"y":y,"size":sz(l1),"a":a,"b":tot,"box":0.6,"bw":0},
             {"text":l2,"y":y+90,"size":sz(l2),"a":a,"b":tot,"box":0.6,"bw":0},
             {"text":"Tap our name below","y":y+205,"size":64,"a":a,"b":tot,"box":0.95,"boxcolor":"white","color":"black","sa":0,"bw":0,"bb":26},
             {"text":"↓","y":(y+300 if y>1000 else min(max(bottom+30,1420),1530)),"size":130,"a":a,"b":tot,"font":"/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","bw":3,"ba":0.6}]
S["name"]=n.replace("_v2","")+"_cta"; S["check"]=[round(tot-1.5,2)]
json.dump(S,open(S["name"]+".json","w"),ensure_ascii=False,indent=1); print(S["name"], tot, "cta y", y)
