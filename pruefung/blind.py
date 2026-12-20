#!/usr/bin/env python3
"""Bereitet eine Blindbewertung vor.

Mischt die Texte aller Bedingungen einer Runde, gibt ihnen zufällige Kennungen (T01, T02, ...)
und schreibt je Text eine Datei mit Aufgabe, Lesern, Zweck und Text. Die Zuordnung
Kennung → Bedingung kommt in eine Schlüsseldatei ausserhalb des Ordners, den die Beurteiler sehen.

Aufruf:
    python3 pruefung/blind.py --aufgaben pruefung/aufgaben/entwicklung.md \
        --bedingung ohne=pruefung/texte/runde0-ohne --bedingung mit=pruefung/texte/runde1-mit \
        --ziel pruefung/bewertungen/runde1/blind --schluessel /pfad/ausserhalb/schluessel.json --seed 1
"""

import argparse
import json
import os
import random
import re


def aufgaben_lesen(pfad):
    """Liest die Aufgaben: Kennung -> {titel, leser, zweck, auftrag, eingabe}."""
    with open(pfad, encoding="utf-8") as f:
        inhalt = f.read()
    aufgaben = {}
    for block in re.split(r"\n## ", inhalt)[1:]:
        kopf, _, rest = block.partition("\n")
        kennung = kopf.split()[0]
        leser = re.search(r"\*\*Leser:\*\*\s*(.+)", rest)
        zweck = re.search(r"\*\*Zweck:\*\*\s*(.+)", rest)
        eingabe = re.search(r"\*\*Eingabe:\*\*\s*`([^`]+)`", rest)
        auftrag = "\n".join(
            z[2:] if z.startswith("> ") else z[1:]
            for z in rest.splitlines() if z.startswith(">")
        ).strip()
        aufgaben[kennung] = {
            "titel": kopf.strip(),
            "leser": leser.group(1).strip() if leser else "",
            "zweck": zweck.group(1).strip() if zweck else "",
            "auftrag": auftrag,
            "eingabe": eingabe.group(1) if eingabe else None,
        }
    return aufgaben


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--aufgaben", required=True)
    p.add_argument("--bedingung", action="append", required=True, help="name=ordner")
    p.add_argument("--ziel", required=True)
    p.add_argument("--schluessel", required=True)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--wurzel", default=".")
    a = p.parse_args()

    aufgaben = aufgaben_lesen(a.aufgaben)
    eintraege = []
    for b in a.bedingung:
        name, ordner = b.split("=", 1)
        for kennung in sorted(aufgaben):
            pfad = os.path.join(ordner, f"{kennung}.md")
            if os.path.exists(pfad):
                eintraege.append({"bedingung": name, "aufgabe": kennung, "pfad": pfad})

    random.Random(a.seed).shuffle(eintraege)
    os.makedirs(a.ziel, exist_ok=True)
    schluessel = {}
    for i, e in enumerate(eintraege, 1):
        tid = f"T{i:02d}"
        auf = aufgaben[e["aufgabe"]]
        with open(e["pfad"], encoding="utf-8") as f:
            text = f.read().strip()
        teile = [
            f"# {tid}",
            "",
            f"**Textsorte und Thema:** {auf['titel'].split('·', 1)[-1].strip()}",
            f"**Leser:** {auf['leser']}",
            f"**Zweck:** {auf['zweck']}",
            "",
            "**Auftrag an den Schreiber:**",
            "",
            "\n".join("> " + z if z else ">" for z in auf["auftrag"].splitlines()),
        ]
        if auf["eingabe"]:
            with open(os.path.join(a.wurzel, auf["eingabe"]), encoding="utf-8") as f:
                vorlage = f.read().strip()
            teile += ["", "**Vorlage, die überarbeitet werden sollte:**", "", "```text", vorlage, "```"]
        teile += ["", "---", "", "**Zu beurteilender Text:**", "", "```text", text, "```", ""]
        with open(os.path.join(a.ziel, f"{tid}.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(teile))
        schluessel[tid] = e

    os.makedirs(os.path.dirname(os.path.abspath(a.schluessel)), exist_ok=True)
    with open(a.schluessel, "w", encoding="utf-8") as f:
        json.dump(schluessel, f, ensure_ascii=False, indent=2)
    print(f"{len(eintraege)} Texte nach {a.ziel}, Schlüssel in {a.schluessel}")


if __name__ == "__main__":
    main()
