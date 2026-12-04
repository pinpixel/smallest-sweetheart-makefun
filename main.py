import json,os,re
M={"happy":"yay","sad":"hug","tired":"nap","anxious":"calm","angry":"vent","excited":"hype","lonely":"alone","bored":"game"}
W=re.compile(r"[^\W_]+").findall
N=lambda s:[w for w in W(s)if w!="I"and w[0].isupper()]
S=lambda s:" ".join(w.lower()for w in W(s))
os.makedirs("/output",exist_ok=True)
for f in os.listdir("/input"):
 if f.endswith(".in"):
  c = json.load(open("/input/" + f, encoding="utf-8"))
  g = c["message"]
  m = {w.lower() for w in W(g) if len(w) > 2}
  R = []
  L = None
  for h in c["history"]:
   if h[0] == "u":
    l = h[6:]
    if any(len(w) > 2 and w.lower() in m for w in W(l)):
     for n in N(l):
      if n not in R: R.append(n)
   else: L = h[11:]
  r = "Oh " + c["name"] + ", " + M[c["mood"]] + "!"
  if R: r += " I remember " + ", ".join(R) + "."
  if L is not None and S(L) == S(r): r += " Yes."
  e = []
  for n in dict.fromkeys(N(g)):
   if e and len(e[-1]) + len(n) < 100: e[-1] += " " + n
   else: e.append(n)
  open("/output/" + f[:-3] + ".out", "w", encoding="utf-8").write(json.dumps({"reply": r, "remember": e}) + "\n")
