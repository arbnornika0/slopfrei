# Mitmachen

Jede Regel in slopfrei nennt ihre Grundlage, und jede Änderung am Skill wird blind geprüft, bevor sie übernommen
wird. Legen Sie Ihrem Beitrag deshalb die Quelle und die Prüfergebnisse bei.

## Was besonders hilft

- **Beurteilungen durch Menschen.** Bisher haben nur KI-Modelle die Texte beurteilt. Bewerten Sie Texte aus
  `pruefung/texte/` nach der [Beurteilungsanleitung](pruefung/beurteilungsanleitung.md) und melden Sie das
  Ergebnis mit der Issue-Vorlage «Beurteilung».
- **Quellen**, vor allem zu Österreich, zum Wortlaut der Normen DIN ISO 24495-1 und DIN 8581-1 (kostenpflichtig)
  und zu KI-Mustern im Deutschen.
- **Fehler**: ein Text, bei dem der Skill etwas erfindet, Fakten verändert oder gegen seine eigenen Regeln
  verstösst. Bitte mit Auftrag, Material und Ergebnis.

## Neue Regeln

1. **Quelle angeben.** Studie, Norm, Leitfaden oder begründete eigene Ableitung. Die Belegstärke steht bei der
   Regel, wie in [`referenz/einfache-sprache.md`](referenz/einfache-sprache.md).
2. **Einem Verständlichmacher zuordnen:** Einfachheit, Gliederung/Ordnung, Kürze/Prägnanz oder Anregende Zusätze.
   Eine Regel, die keinem dient, gehört nicht in den Skill.
3. **Neue Quellen** in [`QUELLEN.md`](QUELLEN.md) eintragen, mit Status: gelesen, sekundär oder unbestätigt.

## Änderungen am Skill testen

Eine Änderung an `SKILL.md` oder `referenz/` kann an anderer Stelle schaden. Prüfen Sie sie so:

1. Lassen Sie Texte mit der neuen Fassung zu den Aufgaben in `pruefung/aufgaben/entwicklung.md` schreiben und
   speichern Sie sie unter `pruefung/texte/<runde>-<schreiber>-mit/`. Die Prüfsätze `pruefsatz.md` und
   `pruefsatz2.md` bleiben unberührt.
2. Mischen und anonymisieren Sie die Texte:
   ```
   python3 pruefung/blind.py --aufgaben pruefung/aufgaben/<datei>.md \
     --bedingung opus-mit=<ordner> --bedingung opus-ohne=<ordner> \
     --ziel <blind-ordner> --schluessel <schluessel.json> --seed <zahl>
   ```
3. Lassen Sie drei unabhängige Beurteiler die Texte blind nach der Beurteilungsanleitung bewerten.
4. Werten Sie aus mit `python3 pruefung/auswertung.py --schluessel <schluessel.json> bewertung-*.json` und
   `python3 pruefung/freigabe.py` mit denselben Argumenten.

Ergebnisse gehören in den Pull Request, auch wenn sie schlechter ausfallen. Den ganzen Ablauf mit
Freigabekriterium beschreibt der [Entwurf](docs/entwurf.md), Abschnitt 7.

## Schreibweise

Schweizer Rechtschreibung: ss statt ß, «Guillemets». Texte im Repository folgen den Regeln des Skills.

## Vor dem Pull Request

```
python3 -m unittest skripte/test_messung.py
```

Die übrigen Prüfungen laufen automatisch auf GitHub.
