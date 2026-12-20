#!/usr/bin/env python3
"""Wertet eine Blindbewertung aus.

Liest die Schlüsseldatei und die Bewertungsdateien der Beurteiler (JSON-Listen) und gibt eine
Markdown-Tabelle aus: Mittelwerte je Bedingung und Verständlichmacher, Abstand zum
Optimalprofil, Treue zum Material, KI-Anmutung, Gesamturteil und Übereinstimmung der Beurteiler.

Aufruf:
    python3 pruefung/auswertung.py --schluessel schluessel.json bewertung-a.json bewertung-b.json ...
"""

import argparse
import itertools
import json
import statistics
from collections import defaultdict

DIMENSIONEN = ["einfachheit", "gliederung", "kuerze", "anregend"]
NAMEN = {
    "einfachheit": "Einfachheit",
    "gliederung": "Gliederung/Ordnung",
    "kuerze": "Kürze/Prägnanz",
    "anregend": "Anregende Zusätze",
}
# Zielbereiche des Optimalprofils auf der Skala −2 … +2 (siehe referenz/hamburger-modell.md)
ZIEL = {"einfachheit": (1, 2), "gliederung": (1, 2), "kuerze": (0, 1), "anregend": (0, 1)}


def abstand(wert, bereich):
    unten, oben = bereich
    return max(unten - wert, 0, wert - oben)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--schluessel", required=True)
    p.add_argument("bewertungen", nargs="+")
    a = p.parse_args()

    with open(a.schluessel, encoding="utf-8") as f:
        schluessel = json.load(f)

    je_text = defaultdict(list)  # tid -> Liste der Bewertungen
    for pfad in a.bewertungen:
        with open(pfad, encoding="utf-8") as f:
            for b in json.load(f):
                je_text[b["id"]].append(b)

    je_bedingung = defaultdict(lambda: defaultdict(list))
    je_aufgabe = defaultdict(lambda: defaultdict(list))
    for tid, liste in je_text.items():
        bed = schluessel[tid]["bedingung"]
        auf = schluessel[tid]["aufgabe"]
        for b in liste:
            for d in DIMENSIONEN:
                je_bedingung[bed][d].append(b[d])
            je_bedingung[bed]["abstand"].append(sum(abstand(b[d], ZIEL[d]) for d in DIMENSIONEN))
            for k in ("treue", "ki_anmutung", "gesamt"):
                je_bedingung[bed][k].append(b[k])
            je_aufgabe[auf][bed].append(b["gesamt"])

    bedingungen = sorted(je_bedingung)
    m = lambda xs: f"{statistics.mean(xs):+.2f}" if xs else "–"
    s = lambda xs: f"{statistics.mean(xs):.2f}" if xs else "–"

    print("| Mass | " + " | ".join(bedingungen) + " |")
    print("|---|" + "---|" * len(bedingungen))
    for d in DIMENSIONEN:
        lo, hi = ZIEL[d]
        print(f"| {NAMEN[d]} (Ziel {lo:+d} bis {hi:+d}) | " + " | ".join(m(je_bedingung[b][d]) for b in bedingungen) + " |")
    print("| Abstand zum Optimalprofil (0 = im Ziel) | " + " | ".join(s(je_bedingung[b]["abstand"]) for b in bedingungen) + " |")
    print("| Treue zum Material (0–2) | " + " | ".join(s(je_bedingung[b]["treue"]) for b in bedingungen) + " |")
    print("| KI-Anmutung (1 = menschlich, 5 = KI) | " + " | ".join(s(je_bedingung[b]["ki_anmutung"]) for b in bedingungen) + " |")
    print("| Gesamturteil (1–10) | " + " | ".join(s(je_bedingung[b]["gesamt"]) for b in bedingungen) + " |")
    n = {b: len(je_bedingung[b]["gesamt"]) for b in bedingungen}
    print("| Anzahl Bewertungen | " + " | ".join(str(n[b]) for b in bedingungen) + " |")

    print("\nGesamturteil je Aufgabe:\n")
    print("| Aufgabe | " + " | ".join(bedingungen) + " |")
    print("|---|" + "---|" * len(bedingungen))
    for auf in sorted(je_aufgabe):
        print(f"| {auf} | " + " | ".join(s(je_aufgabe[auf][b]) for b in bedingungen) + " |")

    # Übereinstimmung: mittlere absolute Differenz zwischen Beurteilerpaaren je Dimension
    diffs, nah = [], []
    for liste in je_text.values():
        for x, y in itertools.combinations(liste, 2):
            for d in DIMENSIONEN:
                diffs.append(abs(x[d] - y[d]))
                nah.append(abs(x[d] - y[d]) <= 1)
    if diffs:
        print(f"\nÜbereinstimmung der Beurteiler: mittlere Differenz {statistics.mean(diffs):.2f} Skalenpunkte, "
              f"{100 * sum(nah) / len(nah):.0f} % der Paare höchstens 1 Punkt auseinander.")


if __name__ == "__main__":
    main()
