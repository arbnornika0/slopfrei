# Nachweis: der Blindtest

Mit slopfrei hielten sich die Texte genauer an das Material. Das Gesamturteil der Beurteiler lag aber in beiden
Prüfsätzen 0,3 bis 0,6 Punkte tiefer als ohne Skill. Das vorab festgelegte Freigabekriterium ist deshalb nicht
erfüllt.

## So wurde gemessen

Wie in den Studien zum Hamburger Modell stuften Beurteiler die Texte ein, ohne zu wissen, wie sie entstanden waren.
Anders als dort waren es KI-Modelle, keine Menschen.

- **Schreiber:** Claude Opus und das kleinere Claude Haiku, je mit und ohne Skill. Ohne Skill bekamen sie denselben
  Auftrag wie ein Nutzer im Chat.
- **Prüfsätze:** Ein Prüfsatz ist eine feste Liste von sechs Aufgaben: zwei Blogartikel, eine Produktseite für
  Fachleser, eine interne E-Mail, die Überarbeitung eines KI-Textes und die Überarbeitung eines Datenschutzhinweises
  oder von Annullierungsbedingungen. Entwickelt wurde der Skill an anderen Aufgaben; die Prüfsätze blieben bis zur
  Messung unberührt. Die Aufgaben von Prüfsatz 2 stellte ein eigener Agent zusammen; der Entwickler sah sie erst bei der Auswertung.
- **Beurteiler:** drei Claude-Sonnet-Agenten. Sie bekamen die 24 Texte eines Prüfsatzes unter Zufallsnummern und
  die [Beurteilungsanleitung](../pruefung/beurteilungsanleitung.md). Sie stuften die vier Verständlichmacher von
  `−−` bis `++` ein, dazu die Treue zum Material (0 bis 2), die KI-Anmutung (1 menschlich bis 5 KI) und ein
  Gesamturteil (1 bis 10).

## Das Freigabekriterium

Festgelegt nach der ersten Entwicklungsrunde und vor der ersten Messung ([Entwurf, Abschnitt 7](entwurf.md)).
Gemittelt über beide Schreiber muss gelten:

1. Jeder Verständlichmacher liegt mit Skill im Optimalprofil oder näher daran als ohne Skill. Das Optimalprofil ist
   der Zielbereich des Hamburger Modells: Einfachheit und Gliederung `+` bis `++`, Kürze und Anregung `0` bis `+`.
2. Die Treue ist mit Skill mindestens gleich hoch, und kein Text mit Skill bekommt von der Mehrheit der Beurteiler
   Treue 0.
3. Das Gesamturteil ist mit Skill bei jedem Schreiber höher und in mindestens vier von sechs Aufgaben nicht tiefer.
4. Die KI-Anmutung ist mit Skill tiefer.
5. Die Kürze liegt mit Skill im Mittel nicht unter 0; der Skill bläht also nicht auf.

## Ergebnisse

Treue, Gesamturteil und KI-Anmutung je Schreiber, Mittelwerte aus je 18 Urteilen (6 Aufgaben, 3 Beurteiler):

| | Opus mit | Opus ohne | Haiku mit | Haiku ohne |
|---|---|---|---|---|
| **Prüfsatz 1** · Treue (0–2) | **1,83** | 1,17 | **1,89** | 1,28 |
| Gesamturteil (1–10) | 7,89 | **8,17** | 7,17 | **7,78** |
| KI-Anmutung (1–5, tiefer ist menschlicher) | 2,28 | 2,28 | 2,78 | 2,72 |
| **Prüfsatz 2** · Treue (0–2) | **1,78** | 1,50 | **1,56** | 1,44 |
| Gesamturteil (1–10) | 7,56 | **8,11** | 7,22 | **7,61** |
| KI-Anmutung (1–5, tiefer ist menschlicher) | **2,56** | 2,61 | **2,72** | 3,00 |

Die vier Verständlichmacher, gemittelt über beide Schreiber (Skala von −2 bis +2):

| | Prüfsatz 1 mit | Prüfsatz 1 ohne | Prüfsatz 2 mit | Prüfsatz 2 ohne |
|---|---|---|---|---|
| Einfachheit | +1,50 | +1,56 | +1,36 | +1,61 |
| Gliederung | +1,36 | +1,83 | +1,61 | +1,92 |
| Kürze | +0,06 | +0,53 | +0,39 | +0,22 |
| Anregende Zusätze | +0,36 | +0,33 | +0,28 | +0,42 |

Prüfsatz 1 erfüllte drei, Prüfsatz 2 vier der fünf Kriterien. Beide Male verfehlt war das Gesamturteil, in
Prüfsatz 1 auch die KI-Anmutung (2,53 mit gegen 2,50 ohne Skill). Bei den vier Verständlichmachern lagen je zwei
Beurteiler nie mehr als einen Punkt auseinander, im Mittel 0,31 Punkte.

So rechnen Sie Prüfsatz 2 nach (für Prüfsatz 1 entsprechend mit `pruefsatz` und `bewertung-ps-*.json`):

```
python3 pruefung/freigabe.py --schluessel pruefung/bewertungen/pruefsatz2/schluessel.json pruefung/bewertungen/pruefsatz2/bewertung-ps2-*.json
```

## Was die Zahlen bedeuten

- **Treue:** Mit Skill lag sie in beiden Prüfsätzen und bei beiden Schreibern höher, deutlich bei Opus und bei Haiku
  in Prüfsatz 1, knapp bei Haiku in Prüfsatz 2. Der Unterschied entstand vor allem bei Blogartikeln und
  Produktseiten, die aus Notizen geschrieben wurden: Ohne Skill ergänzten die Modelle dort Menünamen, Hilfsangebote,
  Nutzenversprechen und Ratschläge, die nicht im Material standen. Bei den Überarbeitungen war der Unterschied klein.
- **Gesamturteil:** Mit Skill lag es tiefer, bei Opus um 0,3 und 0,6 Punkte, bei Haiku um 0,6 und 0,4. In den
  Entwicklungsrunden zwischen den beiden Prüfsätzen lag Opus mit Skill knapp vorn (0,16 bis 0,33 Punkte), Haiku in
  vier von fünf Runden hinten. Dieselben Texte ohne Skill bekamen in verschiedenen Runden Urteile, die bis zu
  0,4 Punkte auseinanderlagen.
- **Eine mögliche Erklärung,** nachträglich gefunden und nicht geprüft: Mit Skill lagen Gliederung und Einfachheit
  etwas tiefer als ohne, wenn auch im Optimalprofil. Das Gesamturteil hing aber am stärksten an der Gliederung
  (r = 0,59), danach an der KI-Anmutung (r = −0,49) und kaum an der Treue (r = 0,15). Genauere Texte brachten
  deshalb kaum Punkte.
- **Für die Praxis:** Der Skill hilft, wo erfundene Details schaden, etwa wenn ein Agent aus Stichworten einen
  Blogartikel oder eine Produktseite schreibt. Wer vor allem flüssige Texte will und die Fakten selbst prüft,
  gewinnt wenig.

Den Modus Beurteilen haben wir einmal geprüft, an 12 Texten mit einer früheren Fassung des Skills. Bei 48
Einstufungen lag der Skill 47-mal höchstens einen Punkt neben dem Mittel der drei Beurteiler, im Mittel 0,31 Punkte.

## Grenzen

- KI beurteilt KI. Ob Menschen gleich urteilen, ist offen.
- Sechs Aufgaben je Prüfsatz sind wenig.
- Nach der ersten Messung wurde Prüfsatz 1 zu Entwicklungsmaterial, und der Skill wurde weiter verändert. Deshalb
  gibt es Prüfsatz 2. Beide gemessenen Fassungen sind als Git-Tags festgehalten (`pruefsatz-fassung`,
  `pruefsatz2-fassung`); den Verlauf aller Runden zeigt der [Entwurf](entwurf.md), Abschnitt 7.

## KI-Detektoren

slopfrei streicht KI-Muster, weil sie Texte schwerer verständlich machen. Tricks gegen Detektoren, etwa unsichtbare
Zeichen oder absichtliche Fehler, lässt er weg: Sie verschlechtern den Text.

Wie Detektoren die Texte einstufen, haben wir nicht gemessen. Eine Messreihe bräuchte die kostenpflichtigen
Schnittstellen der Anbieter; ZeroGPT etwa verbietet automatisierten Zugriff auf seine Webseite ausdrücklich.
Einzelne Texte können Sie von Hand in einen Detektor einfügen.

Detektoren irren sich auch bei Menschen. In einer Studie hielten sieben Detektoren im Mittel 61 % der Aufsätze von
Nicht-Muttersprachlern für KI-Texte, besonders solche mit einfacher Wortwahl (Liang u. a. 2023). Neuere Detektoren
wie Pangram melden dabei nach Angaben des Anbieters kaum noch Fehlalarme (Emi & Spero 2024). Ob Qualitätsregeln
allein einen KI-Text für Detektoren menschlich wirken lassen, hat nach unserer Recherche niemand untersucht.
