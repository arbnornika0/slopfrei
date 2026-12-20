# Mitmachen

Danke, dass Sie slopfrei besser machen wollen. Der Skill lebt von zwei Dingen: Jede Regel ist belegt, und jede
Änderung ist geprüft. Beides gilt auch für Beiträge.

## Was besonders hilft

- **Beurteilungen durch Menschen.** Bisher haben nur KI-Modelle die Texte beurteilt. Wer Texte aus
  `pruefung/texte/` nach der [Beurteilungsanleitung](pruefung/beurteilungsanleitung.md) bewertet, hilft am meisten.
  Bitte die Vorlage «Beurteilung» unter Issues nutzen.
- **Quellen**, vor allem zu Österreich, aus den Normtexten (DIN ISO 24495-1, DIN 8581-1) und zu KI-Mustern im
  Deutschen.
- **Fehler**: ein Text, bei dem der Skill etwas erfindet, Fakten verändert oder gegen seine eigenen Regeln
  verstösst. Bitte mit Auftrag, Material und Ergebnis.

## Regeln für neue Regeln

1. **Quelle angeben.** Studie, Norm, Leitfaden oder begründete eigene Ableitung. Die Belegstärke steht bei der
   Regel, wie in [`referenz/einfache-sprache.md`](referenz/einfache-sprache.md).
2. **Einem Verständlichmacher zuordnen:** Einfachheit, Gliederung/Ordnung, Kürze/Prägnanz oder Anregende Zusätze.
   Eine Regel, die keinem dient, gehört nicht in den Skill.
3. **Neue Quellen** in [`QUELLEN.md`](QUELLEN.md) eintragen, mit Status: gelesen, sekundär oder nicht geprüft.

## Änderungen am Skill testen

Eine Änderung an `SKILL.md` oder `referenz/` kann an anderer Stelle schaden. So wurde der Skill entwickelt, und so
lassen sich Änderungen prüfen:

1. Texte mit der neuen Fassung zu den Entwicklungsaufgaben in `pruefung/aufgaben/` schreiben lassen und unter
   `pruefung/texte/<runde>-<schreiber>-mit/` speichern.
2. Die Texte mischen und anonymisieren:
   ```
   python3 pruefung/blind.py --aufgaben pruefung/aufgaben/<datei>.md \
     --bedingung opus-mit=<ordner> --bedingung opus-ohne=<ordner> \
     --ziel <blind-ordner> --schluessel <schluessel.json> --seed <zahl>
   ```
3. Drei unabhängige Beurteiler bewerten die Texte blind nach der Beurteilungsanleitung.
4. Auswerten mit `python3 pruefung/auswertung.py --schluessel <schluessel.json> bewertung-*.json` und
   `python3 pruefung/freigabe.py` mit denselben Argumenten.

Ergebnisse gehören in den Pull Request, auch wenn sie schlechter ausfallen. Den ganzen Ablauf mit
Freigabekriterium beschreibt der [Entwurf](docs/entwurf.md), Abschnitt 7.

## Schreibweise

Die Dateien des Skills folgen der Schweizer Rechtschreibung (ss statt ß, «Guillemets»). Texte im Repository sind
so geschrieben, wie der Skill es verlangt: kurz, konkret, ohne Floskeln.

## Vor dem Pull Request

```
python3 -m unittest skripte/test_messung.py
```

Die übrigen Prüfungen laufen automatisch auf GitHub.
