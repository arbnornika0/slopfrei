# Änderungen

## 1.1.0 – 2026-12-21

- Prüfliste für jeden Absatz (14 Punkte). Jeder Fund wird behoben; ein unveränderter Absatz braucht in der
  Fundliste einen Grund. Die Prüfliste ersetzt die Regel «Ist die Vorlage schon gut, ändere wenig».
- Neuer Abschnitt «Lange Texte»: Ab etwa 1'000 Wörtern arbeitet der Skill Abschnitt für Abschnitt, stuft jeden
  vorher und nachher ein und hält das Ergebnis in einem Protokoll fest.
- Neue Textsorte «Wissenschaftliche Arbeit und Fachbericht».
- Abwechslung in Satzlänge, Satzanfang und Absatzbau gilt für jede Textsorte.
- Beispiele prüft der Skill einmal je Text, nicht je Absatz. Sie dürfen nichts Neues über die Sache behaupten.
- In E-Mails steht jede Handlung als eigener Satz, ohne Etikett wie «Was Sie tun:».
- `skripte/messung.py --vorlage` vergleicht eine Überarbeitung mit ihrer Vorlage.
- `pruefung/freigabe.py --mit` wertet eine benannte Version aus; neue Daten in `pruefung/bewertungen/gegentest-1.1`.
- Nachweis ergänzt ([docs/nachweis.md](docs/nachweis.md#version-11-lange-texte)).

## 1.0.0 – 2026-12-20

Erste Veröffentlichung.

- Skill `slopfrei`: Schreiben, Überarbeiten und Beurteilen deutscher Texte nach dem Hamburger
  Verständlichkeitsmodell, ergänzt um Leseranalyse, Regeln aus Normen und Leseforschung, einen Katalog deutscher
  KI-Muster und Konventionen für sieben Textsorten.
- Rechtschreibung der Schweiz, Deutschlands und Österreichs; auf Wunsch eine eigene Stimme aus eigenen Texten.
- Messskript `skripte/messung.py` (Satzlängen, Wiener Sachtextformel, Flesch-Amstad, LIX) ohne Zusatzpakete.
- Blindtest mit zwei vorab eingefrorenen Prüfsätzen. Ergebnis: Treue zum Material in beiden höher; Gesamturteil
  in beiden tiefer; das vorab festgelegte Freigabekriterium ist nicht erfüllt. Einzelheiten in
  [docs/nachweis.md](docs/nachweis.md).
- Arbeitstitel bis zur Veröffentlichung: `verstaendlich-schreiben`.
