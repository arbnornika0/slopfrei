# Nachweis: der Blindtest

Version 1.1 prüft jeden Absatz und bearbeitet lange Dokumente Abschnitt für Abschnitt. An einem Kapitel, das bei
der Entwicklung nicht verwendet wurde, zogen alle drei Beurteiler Version 1.1 der Version 1.0 vor. Bei kurzen Texten
schneidet sie nicht schlechter ab als 1.0.

Version 1.0 hielt sich genauer an das Material als Texte ohne Skill, bestand aber das vorab festgelegte
Freigabekriterium nicht: Das Gesamturteil lag 0,3 bis 0,6 Punkte tiefer als ohne Skill. Auch Version 1.1 erfüllt es
bei kurzen Texten nur zu vier von fünf Teilen.

## Version 1.1: lange Texte

### Warum

Ein Test mit einer Abschlussarbeit von rund 100 Seiten zeigte die Schwäche von Version 1.0. Im ersten Durchgang
liess sie in zwei Kapiteln 68 und 86 Prozent der Sätze unverändert. Der Schreib-Agent begründete das in seinem
Bericht so: «Die Vorlage war schon gut. Ich habe wenig umgeschrieben und vor allem umgeordnet.» Version 1.0
erlaubte das: «Ist die Vorlage schon gut […], ändere wenig und sag das.» Eine Fundliste, die das belegt, verlangte
sie nicht.

### Was sich geändert hat

- **Prüfliste für jeden Absatz:** 14 Prüfpunkte zu den vier Verständlichmachern, zu KI-Mustern und zur Treue. Jeder
  Fund wird behoben. Bleibt ein Absatz unverändert, nennt die Fundliste die Stelle, die einer Änderung am nächsten
  kam, und den Grund, warum sie bleibt.
- **Lange Texte:** Ab etwa 1'000 Wörtern arbeitet der Skill Abschnitt für Abschnitt. Die Abschnitte folgen den
  Überschriften; ist einer länger als etwa 600 Wörter, teilt der Skill ihn in Teile von 300 bis 600 Wörtern. Jeder
  Abschnitt wird vor und nach der Überarbeitung auf den vier Skalen eingestuft. Am Schluss folgt ein Durchgang über
  das Ganze, und ein Protokoll hält fest, was sich je Abschnitt geändert hat.
- **Neue Textsorte** «Wissenschaftliche Arbeit und Fachbericht»: Belege bleiben bei ihrer Aussage, Einschränkungen
  bleiben gleich stark, lange Abschnitte bekommen nummerierte Unterkapitel.
- **Abwechslung:** Satzlängen, Satzanfänge und Absatzbau wechseln. Im Modell gehört das zu den Anregenden
  Zusätzen.
- **Abgleich mit der Vorlage:** `skripte/messung.py --vorlage` meldet fehlende Belege, Zahlen und Zitate,
  geänderte Überschriften, wörtlich übernommene Sätze und wiederkehrende Formeln.

### So wurde gemessen

- **Material:** drei Kapitel einer unveröffentlichten Abschlussarbeit an einer Fachhochschule (E-Commerce), mit
  2'400 bis 4'600 Wörtern. Weil die Arbeit nicht veröffentlicht ist, liegen die Texte nicht im Repository.
- **Entwicklung:** an zwei Kapiteln (Grundlagen und Ergebnisse), in fünf Runden. Vor der ersten Bewertung legte
  ein eigener Agent einen Fundschlüssel an, eine Liste von 46 Stellen, die eine gute Überarbeitung ändern müsste.
- **Test:** Das Methodikkapitel kam erst nach der letzten Änderung am Skill zum Einsatz.
- **Schreiber:** Claude Opus, je einmal mit Version 1.0 und mit 1.1.
- **Beurteiler:** drei Claude-Sonnet-Agenten. Wie in Version 1.0 bekamen sie die Vorlage und zwei Überarbeitungen
  unter den Buchstaben X und Y, ohne zu wissen, welche womit entstand. Neben den Werten der
  [Beurteilungsanleitung](../pruefung/beurteilungsanleitung.md) stuften sie den Lesefluss ein (1 abgehackt bis
  5 natürlich) und wählten die bessere Fassung.

### Ergebnisse

Mittelwerte der drei Beurteiler; fett ist der bessere Wert. «Entwicklung» ist der Stand nach der fünften Runde.
In der vierten Runde, die nur das Ergebniskapitel umfasste, zogen noch alle drei Beurteiler Version 1.0 vor.

| | Entwicklung 1.0 | Entwicklung 1.1 | Test 1.0 | Test 1.1 |
|---|---|---|---|---|
| Vorgezogen (Urteile) | 0 von 6 | **6 von 6** | 0 von 3 | **3 von 3** |
| Gesamturteil (1–10) | 7,0 | **8,0** | 7,0 | **7,7** |
| Treue (0–2) | 1,0 | **2,0** | 1,0 | **1,7** |
| Gliederung (−2 bis +2) | +1,8 | **+2,0** | +1,0 | **+2,0** |
| Lesefluss (1–5) | 3,0 | **3,5** | 2,7 | **3,3** |
| KI-Anmutung (1–5, tiefer ist menschlicher) | 3,8 | **3,2** | **2,7** | 3,0 |
| Anregende Zusätze (−2 bis +2) | **−0,2** | −0,7 | −1,0 | −1,0 |
| Sätze der Vorlage wörtlich übernommen | 74 und 80 % | 63 und 72 % | 91 % | 74 % |

Den Fundschlüssel arbeitete Version 1.1 gründlicher ab: Von 46 Stellen waren 25 ganz und 5 teilweise behoben, mit
Version 1.0 waren es 17 ganz und 3 teilweise. Bewertet ist der zweite Durchgang von Version 1.0.

Quellenangaben gingen mit beiden Versionen verloren. Das Messskript meldet in den zwei Kapiteln bei Version 1.0 vier
fehlende Angaben, bei Version 1.1 zwei. Es zählt nur: Ob ein Beleg fehlt oder zwei Sätze mit derselben Quelle
zusammengelegt wurden, prüft es nicht. Im Testkapitel fehlte mit keiner Version eine Quellenangabe.

### Kurze Texte

Ob kurze Texte schlechter werden, zeigt Prüfsatz 2, eine der zwei festen Aufgabenlisten aus dem Test von
Version 1.0. Opus und Haiku schrieben dessen sechs Aufgaben mit Version 1.1 neu. Drei Beurteiler stuften diese
Texte zusammen mit den Texten ohne Skill und mit Version 1.0 ein, insgesamt 36 Texte unter Zufallsnummern:

| | ohne Skill | Version 1.0 | Version 1.1 |
|---|---|---|---|
| Gesamturteil (1–10) | 7,50 | 7,67 | **7,92** |
| Treue (0–2) | 1,53 | **1,97** | 1,92 |
| KI-Anmutung (1–5) | 2,58 | 2,44 | **2,36** |

Der Gewinn kommt von Opus: 8,28 Punkte mit Version 1.1, 7,83 mit 1.0 und 7,50 ohne Skill. Haiku lag in allen drei
Bedingungen bei rund 7,5. Die Unterschiede sind klein: Dieselben Texte ohne Skill bekamen in verschiedenen
Durchgängen Gesamturteile, die bis zu 0,6 Punkte auseinanderlagen.

Das Freigabekriterium erfüllten beide Versionen zu vier von fünf Teilen. Beide verfehlten Punkt 3: Das Gesamturteil
muss bei beiden Schreibern höher liegen als ohne Skill und in mindestens vier von sechs Aufgaben nicht tiefer. Haiku
schrieb mit Version 1.0 im Mittel gleich gut wie ohne Skill, mit Version 1.1 nur in drei von sechs Aufgaben
mindestens so gut.

```
python3 pruefung/freigabe.py --schluessel pruefung/bewertungen/gegentest-1.1/schluessel.json --mit mit-1.1 pruefung/bewertungen/gegentest-1.1/bewertung-gt-*.json
```

### Grenzen von Version 1.1

- Prüfsatz 2 ist kein unabhängiger Test mehr. Eine Zwischenfassung schnitt dort schlechter ab als 1.0, weil sie die
  Anregung je Absatz statt je Text prüfte und deshalb Beispiele erfand. Ihre Korrektur beruht auf diesen Urteilen.
- Der Test mit den kurzen Texten lief mit der korrigierten Zwischenfassung. Danach änderten sich nur noch die Regeln
  für wissenschaftliche Arbeiten, ein Satz zu Wertwörtern und einige Beispiele.
- Getestet wurde an einem einzigen Kapitel aus derselben Arbeit, und nur Opus schrieb die langen Texte.
- Fachtexte mit Version 1.1 bleiben nüchtern: Die Anregenden Zusätze liegen unter dem Optimalprofil. Das
  Testkapitel wirkte mit 1.1 etwas mehr nach KI als mit 1.0 (3,0 gegen 2,7).
- In den Entwicklungsrunden fehlte der Kopie von Version 1.0 das Messskript; im Test hatte sie es.
- KI beurteilt KI, und Sonnet stammt aus derselben Modellfamilie wie die Schreiber.

## Version 1.0

### So wurde gemessen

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

### Das Freigabekriterium

Festgelegt nach der ersten Entwicklungsrunde und vor der ersten Messung ([Entwurf, Abschnitt 7](entwurf.md)).
Gemittelt über beide Schreiber muss gelten:

1. Jeder Verständlichmacher liegt mit Skill im Optimalprofil oder näher daran als ohne Skill. Das Optimalprofil ist
   der Zielbereich des Hamburger Modells: Einfachheit und Gliederung `+` bis `++`, Kürze und Anregung `0` bis `+`.
2. Die Treue ist mit Skill mindestens gleich hoch, und kein Text mit Skill bekommt von der Mehrheit der Beurteiler
   Treue 0.
3. Das Gesamturteil ist mit Skill bei jedem Schreiber höher und in mindestens vier von sechs Aufgaben nicht tiefer.
4. Die KI-Anmutung ist mit Skill tiefer.
5. Die Kürze liegt mit Skill im Mittel nicht unter 0; der Skill bläht also nicht auf.

### Ergebnisse

Treue, Gesamturteil und KI-Anmutung je Schreiber, Mittelwerte aus je 18 Urteilen (6 Aufgaben, 3 Beurteiler); fett
ist der bessere Wert:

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

### Was die Zahlen bedeuten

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

### Grenzen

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
