"""Recount archived decisions. Python 3, standard library only."""
from pathlib import Path
from collections import Counter
import csv

with (Path(__file__).with_name("verdicts.csv")).open(encoding="utf-8",newline="") as f:
    rows=list(csv.DictReader(f))
counts=Counter(r["batch"] for r in rows)
agreement={k:sum(r[k]==r["P0"] for r in rows) for k in ("B2","G","Gplus_archive")}
changes=Counter((r["group"], r["B2"], r["P0"]) for r in rows if r["B2"]!=r["P0"])
print("Packages",dict(counts))
print("Agreement with P0",agreement)
print("B2 to P0 changes",dict(changes))
if counts!={"E8":72,"A4":48} or agreement!={"B2":108,"G":120,"Gplus_archive":120}:
    raise ValueError("Unexpected counts")
if changes!={("missing","INDETERMINATE","REJECT"):6,("binding","INDETERMINATE","REJECT"):2,("binding","PASS","REJECT"):4}:
    raise ValueError("Unexpected transitions")

with Path(__file__).with_name("trace-counts.csv").open(encoding="utf-8") as f:
    trace=Counter((r["offload"],int(r["attributed_activities"])) for r in csv.DictReader(f))
if trace!={("full",5713):4,("partial",5119):4}:
    raise ValueError("Unexpected trace counts")
print("Attributed kernel activities",sum(n*k for (_,n),k in trace.items()))

from statistics import mean, median
def read_csv(name):
    with Path(__file__).with_name(name).open(encoding="utf-8",newline="") as f:
        return list(csv.DictReader(f))

audit=read_csv("audit.csv")
if len(audit)!=len(rows):
    raise ValueError("Mismatched package counts")
for i,(r,f) in enumerate(zip(rows,audit),1):
    bad=int(f["missing_listed_files"])>0 or int(f["executable_digest_conflict"])==1
    if int(f["row"])!=i or ("REJECT" if bad else r["B2"])!=r["G"]:
        raise ValueError("G replay failed at package %d"%i)
print("G reconstructed from B2 and recorded flags:",len(audit))
ts=read_csv("timing.csv")
delta=mean(float(r["detailed_PCV_seconds"])-float(r["quiet_B2_seconds"]) for r in ts)*1000
size=median(int(r["delta_bytes"]) for r in ts)
ns=read_csv("loss.csv")
n=sum(int(r["n_scored"]) for r in ns)
loss=mean(float(r["mean_nll_B_minus_A"]) for r in ns)
if (len(ts),round(delta,3),size,len(ns),n,round(loss,9))!=(12,1.009,14723,200,51000,-0.000879208):
    raise ValueError("Unexpected timing or loss estimate")
print("Mean delta %.3f ms, median added bytes %d"%(delta,size))
print("Paired NLL delta %.9f nat/token across %d scored tokens"%(loss,n))
