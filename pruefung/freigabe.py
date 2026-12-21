#!/usr/bin/env python3
"""Prüft das Freigabekriterium der Schlussmessung (Entwurf, Abschnitt 7.1a).

Erwartet die Bedingungen opus-mit, opus-ohne, haiku-mit und haiku-ohne im Schlüssel. Mit `--mit mit-1.1`
vergleicht es stattdessen opus-mit-1.1 und haiku-mit-1.1 mit den Texten ohne Skill.
«Über beide Schreiber gemittelt» heisst: Mittelwert der beiden Schreiber-Mittelwerte, damit jeder
Schreiber gleich zählt.

Aufruf:
    python3 pruefung/freigabe.py --schluessel schluessel.json bewertung-a.json bewertung-b.json ...
"""

import argparse
import json
import statistics
from collections import defaultdict

DIMENSIONEN = ["einfachheit", "gliederung", "kuerze", "anregend"]
ZIEL = {"einfachheit": (1, 2), "gliederung": (1, 2), "kuerze": (0, 1), "anregend": (0, 1)}
SCHREIBER = ["opus", "haiku"]


def abstand(wert, bereich):
    unten, oben = bereich
    return max(unten - wert, 0, wert - oben)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--schluessel", required=True)
    p.add_argument("--mit", default="mit", help="Bedingung mit Skill, etwa mit-1.1")
    p.add_argument("bewertungen", nargs="+")
    a = p.parse_args()

    with open(a.schluessel, encoding="utf-8") as f:
        schluessel = json.load(f)

    werte = defaultdict(lambda: defaultdict(list))  # bedingung -> mass -> Werte
    gesamt_aufgabe = defaultdict(lambda: defaultdict(list))  # bedingung -> aufgabe -> Werte
    treue_text = defaultdict(list)  # tid -> Treue-Werte
    for pfad in a.bewertungen:
        with open(pfad, encoding="utf-8") as f:
            for b in json.load(f):
                eintrag = schluessel[b["id"]]
                bed = eintrag["bedingung"]
                for k in DIMENSIONEN + ["treue", "ki_anmutung", "gesamt"]:
                    werte[bed][k].append(b[k])
                gesamt_aufgabe[bed][eintrag["aufgabe"]].append(b["gesamt"])
                treue_text[b["id"]].append(b["treue"])

    mw = lambda bed, k: statistics.mean(werte[bed][k])
    beide = lambda bedingung, k: statistics.mean(mw(f"{s}-{bedingung}", k) for s in SCHREIBER)

    ergebnisse = []

    # 1. Jeder Verständlichmacher im Optimalprofil oder näher daran als ohne Skill
    teil = []
    for d in DIMENSIONEN:
        mit, ohne = beide(a.mit, d), beide("ohne", d)
        am, ao = abstand(mit, ZIEL[d]), abstand(ohne, ZIEL[d])
        teil.append((d, mit, ohne, am, ao, am == 0 or am <= ao))
    ok1 = all(t[-1] for t in teil)
    ergebnisse.append(("1. Verständlichmacher im Optimalprofil oder näher als ohne Skill", ok1,
                       "; ".join(f"{d} {mit:+.2f} vs {ohne:+.2f} (Abstand {am:.2f} vs {ao:.2f})"
                                 for d, mit, ohne, am, ao, _ in teil)))

    # 2. Treue mit >= ohne, und kein Skill-Text mit Treue 0 von der Mehrheit
    tm, to = beide(a.mit, "treue"), beide("ohne", "treue")
    null_mehrheit = [tid for tid, ts in treue_text.items()
                     if schluessel[tid]["bedingung"].endswith(f"-{a.mit}") and sum(t == 0 for t in ts) * 2 > len(ts)]
    ok2 = tm >= to and not null_mehrheit
    ergebnisse.append(("2. Treue mit Skill ≥ ohne, kein Skill-Text mehrheitlich Treue 0", ok2,
                       f"{tm:.2f} vs {to:.2f}; mehrheitlich Treue 0: {', '.join(null_mehrheit) or 'keiner'}"))

    # 3. Gesamturteil je Schreiber höher, und in mindestens 4 von 6 Aufgaben nicht tiefer
    teil3 = []
    for s in SCHREIBER:
        gm, go = mw(f"{s}-{a.mit}", "gesamt"), mw(f"{s}-ohne", "gesamt")
        aufgaben = sorted(gesamt_aufgabe[f"{s}-{a.mit}"])
        nicht_tiefer = sum(statistics.mean(gesamt_aufgabe[f"{s}-{a.mit}"][x]) >= statistics.mean(gesamt_aufgabe[f"{s}-ohne"][x])
                           for x in aufgaben)
        teil3.append((s, gm, go, nicht_tiefer, len(aufgaben), gm > go and nicht_tiefer >= 4))
    ok3 = all(t[-1] for t in teil3)
    ergebnisse.append(("3. Gesamturteil je Schreiber höher, in ≥ 4 von 6 Aufgaben nicht tiefer", ok3,
                       "; ".join(f"{s} {gm:.2f} vs {go:.2f}, nicht tiefer in {n} von {k}"
                                 for s, gm, go, n, k, _ in teil3)))

    # 4. KI-Anmutung mit < ohne
    km, ko = beide(a.mit, "ki_anmutung"), beide("ohne", "ki_anmutung")
    ergebnisse.append(("4. KI-Anmutung mit Skill tiefer", km < ko, f"{km:.2f} vs {ko:.2f}"))

    # 5. Kürze mit Skill nicht unter 0
    ku = beide(a.mit, "kuerze")
    ergebnisse.append(("5. Kürze/Prägnanz mit Skill nicht unter 0", ku >= 0, f"{ku:+.2f}"))

    print("| Kriterium | erfüllt | Werte (mit vs ohne Skill) |")
    print("|---|---|---|")
    for name, ok, text in ergebnisse:
        print(f"| {name} | {'ja' if ok else 'nein'} | {text} |")
    alle = all(ok for _, ok, _ in ergebnisse)
    print(f"\nFreigabe: {'ja' if alle else 'nein'} ({sum(ok for _, ok, _ in ergebnisse)} von {len(ergebnisse)} Kriterien erfüllt)")

    print("\nSchwächerer Schreiber (Haiku), Einfachheit und Gliederung:")
    for d in ("einfachheit", "gliederung"):
        print(f"- {d}: {mw(f'haiku-{a.mit}', d):+.2f} mit vs {mw('haiku-ohne', d):+.2f} ohne")


if __name__ == "__main__":
    main()
