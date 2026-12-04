import json,re,os,sys
W=lambda s:re.findall(r"[^\W_]+",s)
N=lambda s:[w for w in W(s) if w!="I" and w[0].isupper()]
L=lambda s:[x.lower() for x in W(s)]
def S(c):
 n=c["name"];g=c["message"];h=c["history"]
 w="yay hug nap calm vent hype friend game".split()["happy sad tired anxious angry excited lonely bored".split().index(c["mood"])]
 mw={x.lower() for x in W(g) if len(x)>2}
 q=[x for x in dict.fromkeys(x for l in h if l[:6]=="user: " and any(len(y)>2 and y.lower() in mw for y in W(l[6:])) for x in N(l[6:])) if x not in W(n)]
 s=" ".join([""]+q)
 r=f"{n}, {w}"+(f", thinking of {' and '.join(q)}" if q else "")+["! tell me?",", and then?","! how are you?"][(sum(map(ord,g))+len(h))%3]
 if len(r)>400:r=n+" "+w+s
 p=[x[11:] for x in h if x[:11]=="companion: "]
 if p and L(r)==L(p[-1]):r="oh "+r if len(r)<398 else w+" "+n+s
 m=[];u=""
 for x in dict.fromkeys(N(g)):
  t=u+" "+x if u else x
  if len(t)<101:u=t
  elif u:m.append(u);u=x
  else:u=x[:100]
 if u:m.append(u)
 return{"reply":r,"remember":m[:10]}
F={"reply":"hi, yay!","remember":[]}
def R(i,o):
 try:a=S(json.loads(open(i,"rb").read()))
 except:a=F
 open(o,"wb").write(json.dumps(a).encode())
a=sys.argv[1:];od=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
if a:
 o=a[1] if len(a)>1 else od+"/"+a[0].split("/")[-1].rsplit(".",1)[0]+".out"
 os.makedirs(os.path.dirname(o) or ".",exist_ok=True);R(a[0],o)
else:
 id=os.environ.get("MAKEFUN_INPUT_DIR","/input")
 try:fs=[f for f in os.listdir(id) if f[-3:]==".in"]
 except:fs=[]
 if fs:
  os.makedirs(od,exist_ok=True)
  for f in fs:R(id+"/"+f,od+"/"+f[:-3]+".out")
 else:
  try:a=S(json.loads(sys.stdin.buffer.read()))
  except:a=F
  sys.stdout.write(json.dumps(a)+"\n")
