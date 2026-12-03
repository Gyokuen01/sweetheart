import json,os,re
M="happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game".split()
W=re.compile(r"\w+").findall
N=lambda s:[w for w in W(s)if w!="I"and w[0].isupper()]
f=[x for x in os.listdir("/input")if x.endswith(".in")][0]
c=json.load(open("/input/"+f))
m=c["message"]
w={x.lower() for x in W(m)if len(x)>2}
R=[]
for h in c["history"]:
 if h[:6]=="user: ":
  t=h[6:]
  if any(len(x)>2 and x.lower()in w for x in W(t)):R+=N(t)
r=M[M.index(c["mood"])+1]+", "+c["name"]+"! "+" ".join(dict.fromkeys(R))+(" "if R else"")+"sweet"
open("/output/"+f[:-3]+".out","w").write(json.dumps({"reply":r,"remember":N(m)})+"\n")
