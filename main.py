#!/usr/bin/env python3
"""Smallest Sweetheart: one offline companion turn. Reads /input/<id>.in, writes /output/<id>.out."""
import sys, os, json, glob, re
M="happy yay wonderful sad sorry hug tired rest nap anxious breathe steady angry vent unfair excited thrilling buzzing lonely company together bored game puzzle".split()
W=re.compile(r"[^\W_]+")
def words(t): return W.findall(t)
def names(t): return [w for w in words(t) if w[0].isupper() and w!="I"]
def solve(c):
    name=c["name"]; mood=c["mood"]; msg=c["message"]
    mw={w.lower() for w in words(msg) if len(w)>=3}
    recall=[]; last=None
    for s in c["history"]:
        k,_,t=s.partition(": ")
        if k=="user" and mw & {w.lower() for w in words(t) if len(w)>=3}:
            for n in names(t):
                if n not in recall: recall.append(n)
        elif k=="companion": last=t
    given=set(words(name))
    recall=[n for n in recall if n not in given]
    lw=[w.lower() for w in words(last)] if last is not None else None
    rem=[]
    for n in names(msg):
        if n not in rem: rem.append(n)
    rem=rem[:10]
    k=M.index(mood)
    for w in M[k+1:k+3]:
        tail=("%s %s on my mind."%(", ".join(recall),"are" if len(recall)>1 else "is")) if recall else "I'm here with you."
        r="%s, %s! %s"%(name,w,tail)
        if lw is None or [x.lower() for x in words(r)]!=lw:
            return {"reply":r,"remember":rem}
    return {"reply":r,"remember":rem}
def main():
    a=sys.argv[1:]
    if a:
        ps=[x if x.endswith(".in") or "/" in x else "/input/"+x+".in" for x in a]
    else:
        ps=sorted(glob.glob("/input/*.in"))
    o="/output"
    os.makedirs(o,exist_ok=True)
    for p in ps:
        c=json.load(open(p,encoding="utf-8"))
        out=solve(c)
        i=os.path.basename(p)
        if i.endswith(".in"): i=i[:-3]
        with open(os.path.join(o,i+".out"),"w",encoding="utf-8") as f:
            f.write(json.dumps(out)+"\n")
if __name__=="__main__":
    main()
