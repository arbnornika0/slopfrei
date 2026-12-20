"""Erzeugt die Grafiken der README (assets/) und das Plugin-Icon.

Aufruf aus dem Projektordner:  python3 assets/grafiken.py

Braucht macOS mit Google Chrome (rendert HTML zu PNG) und die Systemschrift Helvetica Neue.
Die Nachweisgrafik liest die Mittelwerte direkt aus pruefung/bewertungen/.

Gestaltung: Helvetica Neue, schwarz auf weiss (dunkel: GitHub-Hintergrund), eine rote Korrekturlinie.
Die Grafiken sind 1280 px breit gesetzt und werden auf GitHub mit etwa 880 px gezeigt; keine Schrift ist
deshalb kleiner als 17 px gesetzt.
"""
import json, os, shutil, statistics as st, subprocess, tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "assets")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TMP = tempfile.mkdtemp(prefix="slopfrei-grafiken-")
FONT = "'Helvetica Neue', Helvetica, Arial, sans-serif"

THEMEN = {
    "hell": dict(bg="#ffffff", ink="#111111", muted="#5f5f5f", rule="#111111", faint="#d4d4d4", grid="#ebebeb",
                 strike="#e2001a", mit="#257de0", ohne="#f47230", band="rgba(37,125,224,0.10)", bandline="#257de0"),
    "dunkel": dict(bg="#0d1117", ink="#f0f0f0", muted="#a0a6ad", rule="#f0f0f0", faint="#3b4048", grid="#232931",
                   strike="#ff3b4e", mit="#338ced", ohne="#e76624", band="rgba(51,140,237,0.16)", bandline="#338ced"),
}


def render(name, html, w, h, scale=2, ziel=None):
    pfad = os.path.join(TMP, f"{name}.html")
    with open(pfad, "w", encoding="utf-8") as f:
        f.write(html)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    f"--force-device-scale-factor={scale}", f"--window-size={w},{h}",
                    f"--screenshot={ziel or os.path.join(OUT, name + '.png')}", f"file://{pfad}"],
                   check=True, capture_output=True)


def seite(c, w, h, inhalt):
    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{w}px;height:{h}px;background:{c['bg']}}}
.f{{box-sizing:border-box;position:relative;width:{w}px;height:{h}px;color:{c['ink']};font-family:{FONT};
  -webkit-font-smoothing:antialiased;overflow:hidden}}
.m{{color:{c['muted']}}}
h1{{margin:0;font-size:40px;font-weight:700;letter-spacing:-0.025em;line-height:1.1}}
.unter{{font-size:22px;margin-top:10px;line-height:1.35}}
.fuss{{position:absolute;left:72px;right:72px;bottom:40px;font-size:17px}}
del{{text-decoration:none;color:{c['muted']};
  background:linear-gradient({c['strike']},{c['strike']}) 0 56%/100% 0.11em no-repeat}}
svg text{{font-family:{FONT}}}
</style></head><body><div class="f">{inhalt}</div></body></html>"""


BEISPIEL_GESTRICHEN = "Sicherheit ist keine Nebensache, sondern die Grundlage für unsere tägliche Arbeit."
BEISPIEL_QUELLE = "Aus dem Blindtest: ein KI-Entwurf, vom Skill überarbeitet (Aufgabe H11, Prüfsatz 2)"


def banner(c):
    return seite(c, 1280, 540, f"""
<div style="padding:64px 72px 0">
  <div style="font-size:132px;font-weight:700;letter-spacing:-0.05em;line-height:0.95">slopfrei</div>
  <div class="m" style="font-size:30px;line-height:1.35;margin-top:22px">Deutsche Texte, die Menschen verstehen.<br>
  Ein Agent-Skill nach dem Hamburger Verständlichkeitsmodell.</div>
</div>
<div style="position:absolute;left:72px;right:72px;bottom:44px">
  <div style="height:2px;background:{c['rule']};margin-bottom:24px"></div>
  <div style="font-size:25px;line-height:1.5"><del>{BEISPIEL_GESTRICHEN}</del>
  Damit wir alle gesund <del>und unversehrt</del> nach Hause kommen, führen wir ab März vier Neuerungen ein.</div>
  <div class="m" style="font-size:17px;margin-top:14px">{BEISPIEL_QUELLE}</div>
</div>""")


def vorschau(c):
    """Vorschaubild für Link-Karten: wird klein gezeigt, darum wenig Text und gross."""
    return seite(c, 1280, 640, f"""
<div style="padding:84px 88px 0">
  <div style="font-size:200px;font-weight:700;letter-spacing:-0.055em;line-height:0.9">slopfrei</div>
  <div class="m" style="font-size:42px;line-height:1.3;margin-top:30px">Deutsche Texte, die Menschen verstehen.</div>
</div>
<div style="position:absolute;left:88px;right:88px;bottom:76px">
  <div style="height:3px;background:{c['rule']};margin-bottom:30px"></div>
  <div style="font-size:34px;line-height:1.4"><del>{BEISPIEL_GESTRICHEN}</del></div>
</div>""")


MACHER = [("Einfachheit", "kurze Sätze, geläufige Wörter, konkret", (1, 2), "+ bis ++"),
          ("Gliederung/Ordnung", "roter Faden, Wichtiges zuerst", (1, 2), "+ bis ++"),
          ("Kürze/Prägnanz", "nichts Überflüssiges, nicht gedrängt", (0, 1), "0 bis +"),
          ("Anregende Zusätze", "Beispiele, Vergleiche, Anrede", (0, 1), "0 bis +")]


def modell(c):
    x0, x1 = 540, 960
    X = lambda v: x0 + (v + 2) * (x1 - x0) / 4
    oben, zeile = 44, 102
    t = []
    for i, l in enumerate(["−−", "−", "0", "+", "++"]):
        t.append(f'<text x="{X(i-2)}" y="{oben}" text-anchor="middle" font-size="20" fill="{c["muted"]}">{l}</text>')
    for r, (name, was, (a, b), ziel) in enumerate(MACHER):
        y = oben + 62 + r * zeile
        t.append(f'<line x1="{x0}" x2="{x1}" y1="{y}" y2="{y}" stroke="{c["faint"]}" stroke-width="2"/>')
        for i in range(5):
            t.append(f'<line x1="{X(i-2)}" x2="{X(i-2)}" y1="{y-8}" y2="{y+8}" stroke="{c["faint"]}" stroke-width="2"/>')
        t.append(f'<rect x="{X(a)-18}" y="{y-19}" width="{X(b)-X(a)+36}" height="38" rx="19" '
                 f'fill="{c["band"]}" stroke="{c["bandline"]}" stroke-width="2"/>')
        t.append(f'<text x="{x1+44}" y="{y+7}" font-size="20" font-weight="700" fill="{c["ink"]}">{ziel}</text>')
        t.append(f'<text x="0" y="{y-5}" font-size="26" font-weight="700" letter-spacing="-0.01em" fill="{c["ink"]}">{name}</text>')
        t.append(f'<text x="0" y="{y+24}" font-size="19" fill="{c["muted"]}">{was}</text>')
    return seite(c, 1280, 700, f"""
<div style="padding:60px 72px 0">
  <h1>Die vier Verständlichmacher</h1>
  <div class="unter m">Jede Dimension wird für sich auf einer Skala von −− bis ++ beurteilt. Markiert ist das Ziel.</div>
</div>
<svg width="1136" height="470" style="position:absolute;left:72px;top:170px;overflow:visible">{''.join(t)}</svg>
<div class="fuss m">Langer, Schulz von Thun &amp; Tausch (1974); Optimalprofil nach Schulz von Thun (1975)</div>""")


def mittelwerte(ordner, praefix):
    basis = os.path.join(REPO, "pruefung", "bewertungen", ordner)
    schluessel = json.load(open(os.path.join(basis, "schluessel.json")))
    werte = {}
    for r in "ABC":
        for e in json.load(open(os.path.join(basis, f"{praefix}-{r}.json"))):
            bed = schluessel[e["id"]]["bedingung"]
            for m in ("treue", "gesamt", "ki_anmutung"):
                werte.setdefault((bed, m), []).append(e[m])
    return {k: st.mean(v) for k, v in werte.items()}


PRUEFSAETZE = {"Prüfsatz 1": mittelwerte("pruefsatz", "bewertung-ps"),
               "Prüfsatz 2": mittelwerte("pruefsatz2", "bewertung-ps2")}
FELDER = [("treue", "Treue zum Material", "Skala 0 bis 2 · besser →", 1.0, 2.0, [1.0, 1.5, 2.0]),
          ("gesamt", "Gesamturteil", "Skala 1 bis 10 · besser →", 7.0, 8.5, [7.0, 7.5, 8.0, 8.5]),
          ("ki_anmutung", "KI-Anmutung", "Skala 1 bis 5 · ← menschlicher", 2.0, 3.2, [2.0, 2.5, 3.0])]


def nachweis(c):
    links, breite, abstand, oben, zeile = 200, 252, 72, 120, 58
    reihen = [(p, s) for p in PRUEFSAETZE for s in ("opus", "haiku")]
    ypos = lambda i: oben + i * zeile + (22 if i >= 2 else 0)
    unten = ypos(3) + 40
    t = []
    for i, (p, s) in enumerate(reihen):
        t.append(f'<text x="0" y="{ypos(i)+7}" font-size="19" fill="{c["ink"]}">{p} · {s.capitalize()}</text>')
    for k, (m, titel, skala, lo, hi, striche) in enumerate(FELDER):
        x0 = links + k * (breite + abstand)
        X = lambda v: x0 + (v - lo) / (hi - lo) * breite
        t.append(f'<text x="{x0}" y="{oben-72}" font-size="23" font-weight="700" letter-spacing="-0.01em" fill="{c["ink"]}">{titel}</text>')
        t.append(f'<text x="{x0}" y="{oben-44}" font-size="18" fill="{c["muted"]}">{skala}</text>')
        for v in striche:
            t.append(f'<line x1="{X(v)}" x2="{X(v)}" y1="{oben-22}" y2="{unten-12}" stroke="{c["grid"]}" stroke-width="1.5"/>')
            t.append(f'<text x="{X(v)}" y="{unten+12}" text-anchor="middle" font-size="17" fill="{c["muted"]}">{f"{v:.1f}".replace(".", ",")}</text>')
        for i, (p, s) in enumerate(reihen):
            y = ypos(i)
            a = PRUEFSAETZE[p][(f"{s}-ohne", m)]
            b = PRUEFSAETZE[p][(f"{s}-mit", m)]
            t.append(f'<line x1="{X(a)}" x2="{X(b)}" y1="{y}" y2="{y}" stroke="{c["faint"]}" stroke-width="3"/>')
            t.append(f'<circle cx="{X(a)}" cy="{y}" r="11" fill="{c["bg"]}" stroke="{c["ohne"]}" stroke-width="3"/>')
            t.append(f'<circle cx="{X(b)}" cy="{y}" r="7.5" fill="{c["mit"]}"/>')
    legende = (f'<svg width="20" height="20" style="vertical-align:-3px"><circle cx="10" cy="10" r="8" fill="{c["mit"]}"/></svg>'
               f'&nbsp;mit Skill&emsp;<svg width="20" height="20" style="vertical-align:-3px"><circle cx="10" cy="10" r="7.5" '
               f'fill="none" stroke="{c["ohne"]}" stroke-width="2.5"/></svg>&nbsp;ohne Skill')
    return seite(c, 1280, 640, f"""
<div style="padding:60px 72px 0">
  <h1>Blindtest: mit und ohne Skill</h1>
  <div class="unter m">Mittelwerte aus je 18 Urteilen von drei KI-Beurteilern in zwei vorab eingefrorenen Prüfsätzen.</div>
</div>
<div style="position:absolute;right:72px;top:70px;font-size:19px">{legende}</div>
<svg width="1136" height="420" style="position:absolute;left:72px;top:170px;overflow:visible">{''.join(t)}</svg>
<div class="fuss m">Schreiber: Claude Opus und Haiku. Beurteiler: Claude Sonnet, blind. Freigabekriterium nicht erfüllt, Einzelheiten in docs/nachweis.md.</div>""")


def icon(c):
    return seite(c, 1024, 1024, f"""
<div style="display:flex;align-items:center;justify-content:center;height:1024px">
  <div style="font-size:320px;font-weight:700;letter-spacing:-0.055em;line-height:0.88">
    <div style="position:relative;color:{c['muted']}">slop<div style="position:absolute;left:-14px;right:-14px;top:52%;height:30px;background:{c['strike']}"></div></div>
    <div>frei</div>
  </div>
</div>""")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    try:
        for modus, c in THEMEN.items():
            render(f"banner-{modus}", banner(c), 1280, 540)
            render(f"modell-{modus}", modell(c), 1280, 700)
            render(f"nachweis-{modus}", nachweis(c), 1280, 640)
        render("social-preview", vorschau(THEMEN["hell"]), 1280, 640, scale=1)
        render("icon", icon(THEMEN["hell"]), 1024, 1024, scale=1,
               ziel=os.path.join(REPO, ".claude-plugin", "icon.png"))
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    print("fertig")
