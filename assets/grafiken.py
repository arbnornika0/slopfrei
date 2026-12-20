"""Erzeugt die Grafiken der README (assets/) und das Plugin-Icon aus den Bewertungsdaten.

Aufruf aus dem Projektordner: python3 assets/grafiken.py
Braucht macOS mit Google Chrome (rendert HTML zu PNG) und die Systemschrift Helvetica Neue.
Die Nachweisgrafik liest die Mittelwerte direkt aus pruefung/bewertungen/.
"""
import json, os, subprocess, statistics as st, tempfile
REPO=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=f"{REPO}/assets"; W=tempfile.mkdtemp(prefix="slopfrei-grafiken-")
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
os.makedirs(OUT, exist_ok=True)

T={ "hell": dict(page="#ffffff", card="#ffffff", ink="#111111", muted="#5c5c5c", faint="#d6d6d6", grid="#ececec",
                 strike="#e2001a", mit="#257de0", ohne="#f47230", band="rgba(37,125,224,0.12)", bandline="#257de0"),
    "dunkel": dict(page="#0d1117", card="#0d1117", ink="#f0f0f0", muted="#9ea3a8", faint="#3a3f46", grid="#21262d",
                 strike="#ff3b4e", mit="#338ced", ohne="#e76624", band="rgba(51,140,237,0.18)", bandline="#338ced")}
SERIF="'Helvetica Neue', Helvetica, Arial, sans-serif"; SANS=SERIF

def render(name, html, w, h, scale=2, transparent=True):
    p=f"{W}/{name}.html"; open(p,"w",encoding="utf-8").write(html)
    args=[CHROME,"--headless=new","--disable-gpu","--hide-scrollbars",f"--force-device-scale-factor={scale}",
          f"--window-size={w},{h}",f"--screenshot={OUT}/{name}.png"]
    if transparent: args.append("--default-background-color=00000000")
    subprocess.run(args+[f"file://{p}"],check=True,capture_output=True)

def base(c, w, h, body, extra=""):
    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{w}px;height:{h}px;background:transparent;}}
.card{{box-sizing:border-box;width:{w}px;height:{h}px;background:{c['card']};border-radius:0;color:{c['ink']};
font-family:{SERIF};-webkit-font-smoothing:antialiased;overflow:hidden;position:relative}}
.s{{font-family:{SANS}}} .m{{color:{c['muted']}}}
del{{text-decoration:none;color:{c['muted']};background:linear-gradient({c['strike']},{c['strike']}) 0 58%/100% 2.5px no-repeat;}}
{extra}</style></head><body>{body}</body></html>"""

# ---------- Banner / Social preview ----------
def banner(c, w, h, big):
    fs = 132 if big else 118
    body=f"""<div class="card" style="padding:{64 if big else 58}px {80 if big else 72}px">
<div style="font-weight:700;font-size:{fs}px;letter-spacing:-0.045em;line-height:1">slopfrei</div>
<div class="m" style="font-size:{31 if big else 28}px;margin-top:18px;line-height:1.3">Deutsche Texte, die Menschen verstehen.<br>
Ein Agent-Skill nach dem Hamburger Verständlichkeitsmodell.</div>
<div style="position:absolute;left:{80 if big else 72}px;right:{80 if big else 72}px;bottom:{58 if big else 50}px">
<div style="height:2px;background:{c['ink']};margin-bottom:22px"></div>
<div style="font-size:{25 if big else 23}px;line-height:1.5"><del>Sicherheit ist keine Nebensache, sondern die Grundlage für unsere tägliche Arbeit.</del>
Damit wir alle gesund <del>und unversehrt</del> nach Hause kommen, führen wir ab März vier Neuerungen ein.</div>
<div class="s m" style="font-size:{15 if big else 14}px;margin-top:12px">Aus dem Blindtest: ein KI-Entwurf, vom Skill überarbeitet (Aufgabe H11, Prüfsatz 2)</div>
</div></div>"""
    return base(c,w,h,body)

for mode,c in T.items():
    render(f"banner-{mode}", banner(c,1280,500,False),1280,500)
render("social-preview", banner(T["hell"],1280,640,True).replace("border-radius:18px","border-radius:0"),1280,640,scale=1,transparent=False)

# ---------- Modell ----------
ROWS=[("Einfachheit","geläufige Wörter, kurze Sätze, konkret, Fachwörter erklärt",(1,2),"+ bis ++"),
      ("Gliederung/Ordnung","roter Faden, Wichtiges zuerst, sichtbare Ordnung",(1,2),"+ bis ++"),
      ("Kürze/Prägnanz","nichts Überflüssiges, aber nicht gedrängt",(0,1),"0 bis +"),
      ("Anregende Zusätze","Beispiele, Vergleiche, direkte Anrede",(0,1),"0 bis +")]
def modell(c):
    w,h=1280,600; x0,x1=520,960; step=(x1-x0)/4
    X=lambda v:x0+(v+2)*step
    svg=[]
    top=60; rh=86
    labels=["−−","−","0","+","++"]
    for i,l in enumerate(labels):
        svg.append(f'<text x="{X(i-2)}" y="{top-26}" text-anchor="middle" class="s" font-size="17" fill="{c["muted"]}">{l}</text>')
    for r,(n,d,(a,b),z) in enumerate(ROWS):
        y=top+r*rh+34
        svg.append(f'<line x1="{x0}" x2="{x1}" y1="{y}" y2="{y}" stroke="{c["faint"]}" stroke-width="2"/>')
        for i in range(5):
            svg.append(f'<line x1="{X(i-2)}" x2="{X(i-2)}" y1="{y-7}" y2="{y+7}" stroke="{c["faint"]}" stroke-width="2"/>')
        svg.append(f'<rect x="{X(a)-16}" y="{y-17}" width="{X(b)-X(a)+32}" height="34" rx="17" fill="{c["band"]}" stroke="{c["bandline"]}" stroke-width="2"/>')
        svg.append(f'<text x="{x1+44}" y="{y+6}" class="s" font-size="17" font-weight="600" fill="{c["ink"]}">{z}</text>')
        svg.append(f'<text x="0" y="{y-4}" font-size="23" font-weight="700" fill="{c["ink"]}" font-family="{SERIF}" letter-spacing="-0.01em">{n}</text>')
        svg.append(f'<text x="0" y="{y+22}" class="s" font-size="16" fill="{c["muted"]}">{d}</text>')
    body=f"""<div class="card" style="padding:56px 72px">
<div style="font-weight:700;font-size:36px;letter-spacing:-0.025em">Die vier Verständlichmacher</div>
<div class="m" style="font-size:20px;margin-top:8px">Jede Dimension wird für sich auf einer Skala von −− bis ++ beurteilt. Markiert ist das Ziel.</div>
<svg width="1136" height="400" style="position:absolute;left:72px;top:150px;overflow:visible"><style>.s{{font-family:{SANS}}}</style>{''.join(svg)}</svg>
<div class="s m" style="position:absolute;left:72px;bottom:34px;font-size:14px">Langer, Schulz von Thun &amp; Tausch (1974); Optimalprofil nach Schulz von Thun (1975)</div>
</div>"""
    return base(c,w,h,body)
for mode,c in T.items():
    render(f"modell-{mode}", modell(c),1280,600)

# ---------- Nachweis ----------
def mittel(d,pre):
    k=json.load(open(f"{REPO}/pruefung/bewertungen/{d}/schluessel.json"))
    acc={}
    for r in "ABC":
        for e in json.load(open(f"{REPO}/pruefung/bewertungen/{d}/{pre}-{r}.json")):
            b=k[e["id"]]["bedingung"]
            for m in ("treue","gesamt","ki_anmutung"):
                acc.setdefault((b,m),[]).append(e[m])
    return {key:st.mean(v) for key,v in acc.items()}
PS={"Prüfsatz 1":mittel("pruefsatz","bewertung-ps"),"Prüfsatz 2":mittel("pruefsatz2","bewertung-ps2")}
print(json.dumps({p:{f"{b}/{m}":round(v,2) for (b,m),v in d.items()} for p,d in PS.items()},ensure_ascii=False))
PANELS=[("treue","Treue zum Material","0 bis 2",1.0,2.0,[1.0,1.5,2.0],"besser →",False),
        ("gesamt","Gesamturteil","1 bis 10",7.0,8.5,[7.0,7.5,8.0,8.5],"besser →",False),
        ("ki_anmutung","KI-Anmutung","1 bis 5",2.0,3.2,[2.0,2.5,3.0],"← menschlicher",True)]
def nachweis(c):
    w,h=1280,530; lab=170; pw=270; gap=70; top=150; rh=52
    rows=[(p,s) for p in PS for s in ("opus","haiku")]
    svg=[]
    for ri,(p,s) in enumerate(rows):
        y=top+ri*rh+(18 if ri>=2 else 0)
        svg.append(f'<text x="0" y="{y+6}" class="s" font-size="17" fill="{c["ink"]}">{p} · {"Opus" if s=="opus" else "Haiku"}</text>')
    for pi,(m,t,sk,lo,hi,ticks,hint,inv) in enumerate(PANELS):
        x0=lab+pi*(pw+gap); X=lambda v:x0+(v-lo)/(hi-lo)*pw
        svg.append(f'<text x="{x0}" y="{top-86}" font-size="21" font-weight="700" fill="{c["ink"]}" font-family="{SERIF}" letter-spacing="-0.01em">{t}</text>')
        svg.append(f'<text x="{x0}" y="{top-62}" class="s" font-size="15" fill="{c["muted"]}">Skala {sk} · {hint}</text>')
        yb=top+3*rh+18+30
        for tv in ticks:
            svg.append(f'<line x1="{X(tv)}" x2="{X(tv)}" y1="{top-30}" y2="{yb-14}" stroke="{c["grid"]}" stroke-width="1"/>')
            svg.append(f'<text x="{X(tv)}" y="{yb+6}" text-anchor="middle" class="s" font-size="14" fill="{c["muted"]}">{tv:.1f}</text>')
        for ri,(p,s) in enumerate(rows):
            y=top+ri*rh+(18 if ri>=2 else 0)
            a=PS[p][(f"{s}-ohne",m)]; b=PS[p][(f"{s}-mit",m)]
            svg.append(f'<line x1="{X(a)}" x2="{X(b)}" y1="{y}" y2="{y}" stroke="{c["faint"]}" stroke-width="3"/>')
            svg.append(f'<circle cx="{X(a)}" cy="{y}" r="11" fill="{c["card"]}" stroke="{c["ohne"]}" stroke-width="3"/>')
            svg.append(f'<circle cx="{X(b)}" cy="{y}" r="7" fill="{c["mit"]}"/>')
    body=f"""<div class="card" style="padding:52px 72px">
<div style="font-weight:700;font-size:36px;letter-spacing:-0.025em">Blindtest: mit und ohne Skill</div>
<div class="m" style="font-size:20px;margin-top:8px">Mittelwerte aus je 18 Urteilen von drei KI-Beurteilern; zwei vorab eingefrorene Prüfsätze mit je sechs Aufgaben.</div>
<div class="s" style="position:absolute;right:72px;top:62px;font-size:16px;color:{c['ink']}">
<svg width="18" height="18" style="vertical-align:-3px"><circle cx="9" cy="9" r="8" fill="{c['mit']}"/></svg> mit Skill
&nbsp;&nbsp;&nbsp;<svg width="18" height="18" style="vertical-align:-3px"><circle cx="9" cy="9" r="7" fill="none" stroke="{c['ohne']}" stroke-width="2.5"/></svg> ohne Skill</div>
<svg width="1140" height="380" style="position:absolute;left:72px;top:96px;overflow:visible"><style>.s{{font-family:{SANS}}}</style>{''.join(svg).replace(f'y="{top-86}"',f'y="{top-86}"')}</svg>
<div class="s m" style="position:absolute;left:72px;bottom:30px;font-size:14px">Schreiber: Claude Opus und Claude Haiku. Beurteiler: Claude Sonnet, blind. Freigabekriterium in beiden Prüfsätzen nicht erfüllt; Details in der README.</div>
</div>"""
    return base(c,w,h,body)
for mode,c in T.items():
    render(f"nachweis-{mode}", nachweis(c),1280,530)

# ---------- Icon ----------
def icon(c):
    body=f"""<div class="card" style="border-radius:0;width:1024px;height:1024px;display:flex;align-items:center;justify-content:center">
<div style="font-weight:700;font-size:320px;letter-spacing:-0.055em;line-height:0.88;text-align:left">
<div style="position:relative;color:{c['muted']}">slop<div style="position:absolute;left:-14px;right:-14px;top:52%;height:30px;background:{c['strike']}"></div></div>
<div>frei</div></div></div>"""
    return base(c,1024,1024,body)
p=f"{W}/icon.html"; open(p,"w",encoding="utf-8").write(icon(T["hell"]))
subprocess.run([CHROME,"--headless=new","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=1","--window-size=1024,1024",
  f"--screenshot={REPO}/.claude-plugin/icon.png",f"file://{p}"],check=True,capture_output=True)
import shutil; shutil.rmtree(W, ignore_errors=True)
print("fertig")
