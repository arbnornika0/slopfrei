# Forschung 03: KI-Muster, Detektoren, bestehende Skills

Stand: 2026-12-20 · Abrufdatum aller Webquellen: 2026-12-20 · Verfasser: Rechercheur 3 (KI-Agent)

Zweck: Grundlage für `referenz/ki-muster.md`, für das Nebenziel 9 des Entwurfs und für die Abgrenzung zu
bestehenden Skills. Andere Rechercheure decken das Hamburger Modell und die Stilregeln ab.

## 0. Lesehinweise

**Quellenstatus** (Details im Literaturverzeichnis, Abschnitt 6):

- «gelesen»: Seite oder Dokument wurde geöffnet. Der Zusatz sagt, wie weit: «Volltext, gezielt» heisst, der Volltext
  lag als Text vor und wurde an den genannten Stellen gelesen. «nur Abstract» heisst, nur die arXiv-Übersichtsseite
  wurde gelesen.
- «nur aus Sekundärquelle»: Die Aussage stammt aus einem Suchergebnis oder aus einer Seite, die über die Quelle berichtet.
- «unbestätigt»: keine geöffnete Quelle trägt die Aussage.

**Belegstärke der Muster** (Abschnitt 2):

| Stufe | Bedeutung |
|---|---|
| S1 | Empirische Studie (Fachzeitschrift, Konferenz oder Preprint). Sprache und Modellgeneration sind vermerkt. |
| S2 | Seriöse Beobachtungssammlung: Wikipedia «Signs of AI writing» (en) und «Anzeichen für KI-generierte Inhalte» (de). Beides sind Community-Essays, keine empirischen Studien. Beide warnen selbst, dass kein Merkmal allein etwas beweist. |
| S3 | Auswertung ausserhalb der Peer-Review (Blogstudie, Fachjournalismus). |
| S4 | Nur Praxisbeobachtung (Skills, Ratgeber, Erfahrungswerte). |

**Allgemeine Warnung, die für den ganzen Katalog gilt:** Die en-Wikipedia schreibt, dass viele dieser Merkmale auch in
Leitartikeln, Blogs und Fan-Fiction vorkommen. Die de-Wikipedia schreibt, die Merkmale seien nicht exklusiv für
LLMs und menschliche Überarbeitung könne sie entfernen. Die Autoren der deutschen Überschusswort-Auswertung
(korrektur.de) betonen, ihr Befund sei kein Nachweis für KI-Bearbeitung. Der Katalog taugt deshalb als
Qualitätsregel für den Text, nicht als Beweis über seine Herkunft.

## 1. Forschung zu sprachlichen Merkmalen von LLM-Texten (2023 bis 2026)

### 1.1 Wortschatz

**Kobak, González-Márquez, Horvát, Lause (2024/2025).** Die Studie vergleicht über 15 Millionen englischsprachige
PubMed-Abstracts von 2010 bis 2024. Sie misst, welche Wörter 2024 häufiger vorkommen, als der Trend von 2021/2022
erwarten liess («excess words»). Belegte Zahlen (Volltext, gezielt):

- Seltene Wörter mit starkem Überschuss: «delves» (Häufigkeitsverhältnis r = 28,0), «underscores» (13,8),
  «showcasing» (10,7). Häufige Wörter: «potential» (Differenz δ = 0,052), «findings» (0,041), «crucial» (0,037).
- 2024 gab es 379 Überschuss-Stilwörter. 66 % davon sind Verben, 14 % Adjektive. In früheren Jahren (Covid) bestand der
  Überschuss fast nur aus Inhaltswörtern, vor allem Nomen (79,2 % der Inhaltswörter).
- Mindestens 13,5 % der Abstracts von 2024 wurden mit LLMs bearbeitet (Untergrenze, laut arXiv-Seite).
  Die Spanne je Teilkorpus reicht bis 40 %.
- Veröffentlicht in *Science Advances*, 2. Juli 2025 (laut arXiv-Seite; Band und Seiten nicht geprüft).

Grenzen: Englisch, Biomedizin, Korrelation zum Erscheinen von ChatGPT. Die Studie sagt nichts über Deutsch.

**Juzek & Ward (COLING 2025).** Die Autoren fragen, warum Wörter wie «delve» so häufig sind. Sie finden keinen Beleg,
dass Architektur, Algorithmus oder Trainingsdaten die Ursache sind. Ihre Tests sind «mit einer Rolle von RLHF
vereinbar», mehr nicht (nur Abstract gelesen). Die Ursache ist also offen.

**Reinhart u. a. (PNAS 2025)**, Wortschatz-Teil: GPT-4o-Texte enthalten Wörter wie «camaraderie», «palpable»,
«tapestry», «intricate» mehr als 100-mal so häufig wie Menschentexte. «tapestry» kommt in 23 % und «amidst» in 27 %
der GPT-4o-Ausgaben vor. Bei Basismodellen ohne Anweisungstraining ist der Effekt deutlich kleiner (Volltext der
arXiv-Fassung, gezielt).

**Sun u. a. (ICML 2025).** Ein Klassifikator erkennt mit 97,1 % Genauigkeit, welches von fünf LLMs (ChatGPT, Claude,
Grok, Gemini, DeepSeek) einen Text geschrieben hat. Die Unterschiede liegen im Wortschatz und bleiben bestehen, wenn ein
anderes LLM den Text umschreibt, übersetzt oder zusammenfasst (nur Abstract). Folge: Es gibt keinen einheitlichen
«KI-Stil», sondern modellspezifische Eigenheiten, und Umschreiben löscht sie nicht.

**Zum Deutschen:**

- **korrektur.de (Lohrer, Stand 2026-12-04)** wendet Kobaks Methode auf 35'937 deutsche Abstracts aus OpenAlex an
  (2015 bis 2025). Es ist eine Blogstudie ohne Peer-Review. 17 Stilwörter: betonen, effektiv, effektive, Einblicke,
  entscheidend, Fokus, gezielte, grundlegende, Herausforderungen, insbesondere, methodische, potenzielle,
  strukturierte, trägt, verbindet, wertvolle, zentrale. Beispiele für 2025 (Anteil der Abstracts, Erwartung, Verhältnis):
  «gezielte» 2,21 % gegenüber 0,47 % (4,71), «wertvolle» 1,75 % gegenüber 0,56 % (3,10), «zentrale» 6,25 % gegenüber
  2,90 % (2,15), «Herausforderungen» 8,46 % gegenüber 5,00 % (1,69). 35,7 % der Abstracts von 2025 enthalten
  mindestens ein Stilwort (2022: 23,7 %). Die Autoren nennen selbst Grenzen: Korrelation, Übersetzungsprogramme
  erzeugen dieselben Wörter, die Wörter wurden auf denselben Daten gefunden und gezählt, die Handprobe beurteilte
  ein KI-Modell.
- **Irrgang u. a. (KONVENS 2024, TU Berlin)** untersuchen deutsche LLM-Texte (Llama 2, GPT-3.5 und weitere, also
  inzwischen alte Modelle) gegen deutsche Menschentexte aus der Zeit vor 2016 (Zeitung, Wikipedia, Wissenschaft,
  Literatur, Blogkommentare). Von 75 linguistischen Merkmalen blieben 6 bei mindestens drei Gruppenvergleichen
  signifikant: wiederholte Lemmata und maximale Satzähnlichkeit (am deutlichsten), Fremdwörter, Wahrscheinlichkeit
  positiver Stimmung, Diskursmarker, Analyse-/Vergleichswörter. Menschentexte haben niedrigere maximale
  Satzähnlichkeit, also mehr Variation in Satzbau und Inhalt. Die Autoren deuten wiederholte Lemmata, ähnliche
  Sätze sowie überstrapazierte Adverbien und Diskursmarker als Zeichen schwächerer Generierungen. Zentraler
  Befund der Arbeit: Detektoren generalisieren schlecht über Generatoren (Volltext, gezielt).
- **Coh-Metrix für Deutsch (Baumartz u. a., arXiv 2612.02824)**: KI-Texte haben kein einheitliches linguistisches Profil.
  Die Unterschiede sind mehrdimensional und hängen vor allem von der Textsorte ab. In Bundestagsreden 2017 bis 2026
  stieg der Anteil «KI-ähnlicher» Reden laut einem Detektor der Autoren von höchstens 3,3 % bis 2024 auf 12 % in
  2025 und 2026. Der Rückgang der sprachlichen Komplexität zeigt sich vor allem als kürzere Sätze (nur Abstract).

### 1.2 Syntax

**Reinhart u. a. (PNAS 2025; arXiv 2410.16107)** vergleichen mit Biber-Merkmalen (66 Merkmale) parallele Korpora aus
Menschen- und LLM-Texten (Llama 3 in mehreren Varianten, GPT-4o). Befunde (Volltext der arXiv-Fassung):

- Anweisungsgetunte Modelle weichen stärker vom Menschen ab als Basismodelle. Grössere Modelle sind nicht
  menschenähnlicher.
- GPT-4o: Partizip-I-Nebensätze («present participial clauses») 5,3-mal so häufig wie bei Menschen (Cohen's d = 1,38);
  Nominalisierungen 2,1-mal; «that»-Sätze als Subjekt 2,6-mal; Wortgruppen-Koordination 1,9-mal; Passiv ohne Agens
  ungefähr halb so oft. Über alle anweisungsgetunten Modelle: Partizipialsätze 2- bis 5-mal, Nominalisierungen 1,5- bis
  2-mal.
- Die Autoren fassen es als «informationsdichten, nomenlastigen» Stil zusammen, der auch bei der Aufforderung,
  umgangssprachlich zu schreiben, bleibt. Er passt nicht zu den Konventionen der Textsorte.

**Wichtig für den Entwurf:** Reinhart finden gerade *keine* gleichförmige Satzlänge als Hauptmerkmal, sondern einen
dichten Nominalstil. Das Bild «KI schreibt gleich lange Sätze» ist damit nur teilweise gestützt:

- Muñoz-Ortiz u. a. (arXiv 2308.09067; englische Nachrichtentexte, sechs LLMs): Menschliche Satzlängen streuen
  stärker, Menschen nutzen mehr verschiedene Wörter (nur Abstract).
- Irrgang u. a. (Deutsch): Menschentexte haben niedrigere maximale Satzähnlichkeit.
- Coh-Metrix für Deutsch: KI-ähnliche Reden haben kürzere Sätze (nicht längere und nicht gleichförmigere).
- El Attar u. a. (arXiv 2606.04177; Englisch, 284 Merkmale, 30 LLMs, 10 Domänen): Viele früher vorgeschlagene
  Indikatoren hängen stark vom Modell oder von der Textsorte ab. Die Ausnahme: Masse für lexikalische Reichhaltigkeit
  sind über Modelle und Domänen hinweg robuste Signale (nur Abstract; welche Richtung im Einzelfall gilt, wurde nicht geprüft).

### 1.3 Diskurs und Pragmatik

Für Formelhaftigkeit, Dreierreihen, Schlusszusammenfassungen, Absicherungen, fehlende Haltung und fehlende
Einzelheiten fand ich **keine empirische Studie**, die ich öffnen konnte. Belegt sind sie nur als Beobachtungen
(Wikipedia en/de, S2) und in Skills (S4). Die nächsten empirischen Anhaltspunkte:

- Irrgang u. a.: Diskursmarker und Adverbien sind bei LLM-Texten auffällig (Deutsch, alte Modelle).
- Reinhart u. a.: «Wortgruppen-Koordination» ist bei GPT-4o 1,9-mal häufiger. Das ist verwandt mit Aufzählungen,
  aber nicht dasselbe wie die Dreierregel. Die Dreierregel selbst wurde dort nicht gemessen.
- Muñoz-Ortiz u. a.: LLM-Nachrichtentexte nutzen mehr Zahlen, Symbole, Hilfsverben und Pronomen («objektivere»
  Sprache) und weniger negative Emotionen als Menschentexte.
- Kein Beleg fand sich für «keine Haltung», «generisch» oder «keine Einzelheiten» als gemessenes Merkmal. Die
  en-Wikipedia nennt vage Zuschreibungen, werbliche Töne und das Vermeiden konkreter Vergleiche als Signale (S2).

### 1.4 Zeitliche Instabilität

Die Merkmale wandern mit den Modellgenerationen. Die en-Wikipedia datiert ihre Abschnitte (2023 bis 2024,
2024 bis 2025, Mitte 2026) und nennt Em-Dash-Häufung als Zeichen für 2022 bis September 2026 mit geringerem Gewicht.
Sie beschreibt Modelle von Mitte 2026 als solche mit kürzeren Sätzen und mehr Punkten und Kommas. Irrgangs Befunde
stammen von Modellen aus 2023. Ein Katalog ist deshalb ein Schnappschuss und muss mit Datum versehen werden.

## 2. Katalog deutscher KI-Muster

Abkürzungen für die Verständlichmacher, gegen die ein Muster verstösst: **E** = Einfachheit, **G** =
Gliederung–Ordnung, **K** = Kürze–Prägnanz, **A** = anregende Zusätze (hier: Effekthascherei und Leerlauf an
dieser Stelle), **L** = Leserbezug (Vorstufe laut Entwurf 6.1). Die Zuordnung ist meine Einschätzung auf Grundlage
des Entwurfs. Sie muss gegen die Modell-Recherche (Recherche 01) abgeglichen werden. Die Beispiele stehen in der Form, in der die
genannte Quelle sie bringt, und sind keine Häufigkeitsaussage.

| Nr. | Muster | Beispiele | Belegstärke und Quelle | Verstoss gegen |
|---|---|---|---|---|
| **Wortschatz** | | | | |
| 1 | Bedeutungsüberhöhung | «spielt eine zentrale Rolle», «dient als Zeugnis», «Wendepunkt», «tiefes Erbe», «von grosser Bedeutung» | S2: de.wikipedia (die drei mittleren), en.wikipedia (Entsprechungen «stands as», «testament»); die übrigen S4: humanizer-german | K, A |
| 2 | Werbesprache | «atemberaubend», «im Herzen von», «besticht durch» | S2: de.wikipedia («atemberaubend», «im Herzen von»); «besticht durch» nur S4 | A, K |
| 3 | Bewertende Allerweltswörter | «zentrale», «entscheidend», «wertvolle», «gezielte», «grundlegende», «Herausforderungen», «Fokus», «Einblicke», «insbesondere» | S3: korrektur.de (deutsche Abstracts, nur Korrelation) | K, E |
| 4 | Modische Abstrakta und Adjektive | «facettenreich», «vielschichtig», «essenziell», «nahtlos», «tiefgreifend», «robust», «Synergie», «Paradigmenwechsel», «eine Vielzahl von» | S4: humanizer-german. Keine Studie, nicht in der de-Wikipedia-Liste. «ganzheitlich»: **unbestätigt**, in keiner geöffneten Quelle | E, K |
| 5 | «eintauchen» | «Lassen Sie uns eintauchen» | S4: humanizer-german. Englisches Gegenstück «delve»: S1 (Kobak, r = 28,0). Übertragung auf Deutsch **unbestätigt** | A, E |
| 6 | Wörtlich übersetzte Wendungen | «ein Testament für», «am Ende des Tages», «macht Sinn» | S4: humanizer-german, netresearch. Englisch «tapestry»: S1 (Reinhart) | E, L |
| **Diskurs und Wendungen** | | | | |
| 7 | Einleitungsfloskeln | «In der heutigen Zeit», «Es ist wichtig zu beachten, dass». «In der heutigen schnelllebigen Welt» im genauen Wortlaut: **unbestätigt** | S4: humanizer-german (die ersten beiden) | K, L |
| 8 | Übergangsfloskeln | «darüber hinaus», «ausserdem», «ferner», «nicht zuletzt» | S2: de.wikipedia. Verwandt: S1 Irrgang (Diskursmarker, Deutsch, Modelle von 2023) | G, K |
| 9 | Zusammenfassungsformeln | «Zusammenfassend lässt sich sagen», «abschliessend», «insgesamt», «Fazit» am Ende | S2: de.wikipedia. Der Wortlaut «Zusammenfassend lässt sich sagen» steht in S4: humanizer-german | K, G |
| 10 | Negative Parallelismen | «nicht nur … sondern auch», «es geht nicht um X, sondern um Y» | S2: de.wikipedia, en.wikipedia; S4: blader/humanizer, stop-slop | K, A |
| 11 | Dreierreihen | «X, Y und Z», «sowohl … als auch» | S2: de.wikipedia, en.wikipedia. S1 nur verwandt: Koordination 1,9-mal (Reinhart), nicht dasselbe | K, A |
| 12 | Vage Autoritäten | «Studien zeigen», «Experten betonen», «Branchenberichte» | S2: de.wikipedia, en.wikipedia | E (Konkretheit), L |
| 13 | Absicherungen | «möglicherweise», «unter Umständen», Vorbehalte zur Quellenlage | S2: en.wikipedia (Hedging-Hinweise, nach Modell und Jahr verschieden); S4: humanizer-german | K, L |
| 14 | «Herausforderungen»-Schema | «Trotz … steht … vor Herausforderungen», dann hoffnungsvoller Ausblick | S2: en.wikipedia, de.wikipedia | G, K |
| 15 | Positive Schlussformel | «Die Zukunft sieht vielversprechend aus» | S2: en.wikipedia (spekulativer Schluss); S4: humanizer-german | K, A |
| 16 | Chatbot-Reste und Unterwürfigkeit | «Natürlich!», «Ich hoffe, das hilft», «Tolle Frage!» | S2: de.wikipedia (eindeutiges Zeichen, die ersten beiden); S4 für «Tolle Frage» | L |
| 17 | Synonymkreisel | «Forscher / Wissenschaftler / Experte» für dieselbe Person | S4: humanizer-german. en.wikipedia führt «elegant variation» als Überschrift, Text nicht gelesen | E |
| **Satzbau** | | | | |
| 18 | Partizip-I-Anhängsel | «…, was die Bedeutung unterstreicht» / «…, unterstreichend», «ermöglichend» | S2: de.wikipedia («Oberflächliche Analysen mit Partizip-I-Konstruktionen»). S1 nur englisch: 2- bis 5-mal (Reinhart). Übertragung der Zahl aufs Deutsche **unbestätigt** | K, E |
| 19 | Nominalstil | «wird … vorgenommen», «zur Anwendung bringen» | S1 englisch: Nominalisierungen 1,5- bis 2,1-mal (Reinhart). Deutsch: S4 (humanizer-german «Behördensprech») | E |
| 20 | Kopula-Vermeidung | «dient als», «fungiert als», «stellt … dar», «bietet» | S2: en.wikipedia («serves as», «boasts»). Deutsche Entsprechung nur S4 | E |
| 21 | Wiederholte Wörter und ähnliche Sätze | gleiche Lemmata, gleiche Satzgerüste im selben Text | S1: Irrgang (Deutsch, Modelle von 2023) | K, G |
| 22 | Gleichförmiger Rhythmus | immer ähnlich lange, ähnlich gebaute Sätze | Gemischt. S1: Muñoz-Ortiz (Englisch: Menschen streuen mehr), Irrgang (Deutsch). Gegenbefund: Coh-Metrix de (KI-ähnlich = kürzere Sätze), Reinhart (Hauptmerkmal ist Dichte) | kein Verständlichmacher verlangt Variation. Indirekt: A (Monotonie), E |
| **Zeichensetzung und Form** | | | | |
| 23 | Gedankenstrich-Häufung | Halbgeviertstrich – in jedem Absatz | S2: de.wikipedia (nur zusammen mit anderen Hinweisen), en.wikipedia (geringes Gewicht, zeitlich begrenzt); S4: stop-slop (Verbot) | keiner direkt |
| 24 | Semikolon statt Punkt | «…; …» | S2: de.wikipedia | keiner direkt |
| 25 | Doppelpunkt-Teaser, rhetorische Frage als Auftakt | «Das Ergebnis? …», «Die Wahrheit?» | S4: blader/humanizer («staging instead of stating»), stop-slop («rhetorical setups»). Keine Studie. Kein Beleg in den geöffneten Wikipedia-Abschnitten | A, K |
| 26 | Leseranrede als Effekt | «Stell dir vor …», «Stellen Sie sich vor …» | S4. Weder Studie noch Wikipedia-Beleg gefunden. Die Verbindung zu KI-Texten ist **unbestätigt** | A |
| 27 | Listen-Look | Fettdruck, Aufzählungen, Emojis, Zwischentitel-Flut, Markdown | S2: de.wikipedia (Markdown allein kein starkes Signal), en.wikipedia | G (äussere statt innere Ordnung), A |
| 28 | Typografie | gerade Anführungszeichen statt «…» (CH), Title Case in Überschriften | S2: en.wikipedia (curly quotes, title case); die Schweizer Variante ist S4 | keiner direkt |
| **Pragmatik** | | | | |
| 29 | Ohne Einzelheiten | kein Beispiel, keine Zahl, kein Name, «Menschen nutzen …» | S2: en.wikipedia (vermeidet konkrete Vergleiche); «Menschen» generisch: S4 | E (Anschaulichkeit), L |
| 30 | Erzwungene Ausgewogenheit, keine Haltung | «einerseits … andererseits», «es kommt darauf an» | S4: humanizer-german («künstliche Ausgewogenheit»). Keine Studie | L, K |
| 31 | Dem Leser Bekanntes erklären | falsches Leserbild | S4: blader/humanizer (Kategorie «Wrong reader») | L, K |
| **Anglizismen-Strukturen** | | | | |
| 32 | Englische Verben und Kollokationen | «failt», «triggern», «blockiert auf X» | S4: netresearch. Verwandt S1: Fremdwörter als Merkmal bei Irrgang (Deutsch, Modelle von 2023) | E, L |
| 33 | Englischer Satzaufbau | Satz für Satz übersetzt wirkende Deutsche Sätze | S4: netresearch | E |

**Einordnung der Belegstärke:** Nur wenige Muster haben eine Studie im Deutschen (Nr. 3 als Blogstudie, Nr. 8, 21, 22
und 32 über Irrgang, mit alten Modellen). Die meisten stützen sich auf die Wikipedia-Sammlungen, die selbst mahnen,
einzelne Merkmale nicht als Beweis zu lesen. Für Nr. 4, 5, 7, 25, 26 und 30 gibt es in dieser Recherche keinen besseren
Beleg als Skill-Listen. Der Skill sollte sie als «Hinweis auf Leerlauf» führen und nicht als Fakten über KI-Texte.

## 3. Wie Detektoren arbeiten

### 3.1 Verfahren

| Detektor | Prinzip | Gelesen |
|---|---|---|
| **DetectGPT** (Mitchell u. a. 2023) | Text von LLMs liegt laut den Autoren in Bereichen negativer Krümmung der Log-Wahrscheinlichkeit. Der Text wird mit einem Fremdmodell (z. B. T5) zufällig verändert und die Wahrscheinlichkeit verglichen. Kein Training nötig. AUROC 0,81 auf 0,95 bei GPT-NeoX-20B-Nachrichten. | nur Abstract |
| **Binoculars** (Hans u. a. 2024) | Verhältnis aus Perplexität und «Kreuz-Perplexität» zweier eng verwandter Modelle. Zero-Shot. Über 90 % der ChatGPT-Texte bei 0,01 % Fehlalarm (Eigenangabe). Die Autoren sagen selbst, dass die Erkennung in ressourcenarmen Sprachen schwach ist, weil das eingesetzte Falcon-Paar dort schlecht generiert. Bei Aufsätzen von Nicht-Muttersprachlern 99,67 % Genauigkeit, mit und ohne Korrektur. | Volltext, gezielt |
| **Ghostbuster** (Verma u. a., NAACL 2024) | Merkmale aus schwächeren Sprachmodellen, strukturierte Suche über Kombinationen, Klassifikator darauf. Braucht keine Token-Wahrscheinlichkeiten des Zielmodells. F1 99,0 auf eigenen Datensätzen. Die Binoculars-Autoren schreiben, Ghostbuster erkenne verlässlich nur ChatGPT, nicht LLaMA-Texte. | nur Abstract; Gegenaussage aus dem Binoculars-Volltext |
| **GPTZero** | Anfangs Perplexität (wie vorhersehbar der Text für ein Sprachmodell ist) und «Burstiness» (wie stark Perplexität und Satzmuster im Text schwanken). Laut GPTZero-Seite wird beides seit Herbst 2023 nicht mehr für die Erkennung benutzt. Heute ein mehrstufiges Deep-Learning-System (sieben Komponenten laut Eigenangabe); Technical Report arXiv 2602.13042 beschreibt GPTZero 5.0 mit hierarchischer Multi-Task-Architektur und automatisiertem Red-Teaming. Die Seite räumt ein, dass Mischtexte, kurze Texte und leicht überarbeitete KI-Texte schwer sind. | Seiten gelesen; Report nur Abstract |
| **Pangram** (Emi & Spero 2024) | Transformer-Klassifikator, kein Perplexitätsmass. Trainingsidee: «hard negative mining with synthetic mirrors». Menschliche Dokumente, die der Klassifikator fälschlich als KI einstuft, werden gesammelt. Zu jedem wird per «Mirror Prompt» ein KI-Gegenstück erzeugt, das zu Thema und Länge passt. Danach wird neu trainiert. Die Mirror Prompts werden je Textsorte von Hand abgestimmt, damit offensichtliche KI-Verräter (Titelzeile, «Sure, here is …») nicht das Lernsignal werden. | Volltext, gezielt |

Alle Leistungszahlen von Pangram, GPTZero und Binoculars sind Eigenangaben der Anbieter oder Autoren. Eine unabhängige
Prüfung von Pangram auf Deutsch habe ich nicht gefunden.

### 3.2 Pangram im Einzelnen

- **Benchmark (Eigenangabe):** 10 Textsorten, 8 LLMs. Genauigkeit 99 %. Der Bericht nennt für GPTZero 2 % Fehlalarme
  und 10,02 % verpasste KI-Texte, für Originality 9,24 % Fehlalarme. Die Autoren schreiben, GPTZero und Originality
  versagten bei GPT-4-Texten (Stand des Berichts 2024).
- **Nicht-Muttersprachler:** 0 % Fehlalarme auf den 91 TOEFL-Aufsätzen von Liang u. a. (diese wurden aus dem
  Training ausgenommen), 0,09 % auf 3'907 ELLIPSE-Aufsätzen.
- **Mehrsprachigkeit:** Seit Juli 2024 (Bericht, Tabelle 4; die Zeilen der Tabelle sind im Text nicht eindeutig
  zuzuordnen). Der Blogbeitrag «multilingual v2» nennt für Deutsch 99,85 % Genauigkeit, 0,00 % Fehlalarme,
  0,32 % verpasste KI-Texte, bei rund 2'000 Dokumenten je Sprache. Menschentexte waren Rezensionen, Nachrichten und
  Wikipedia, KI-Texte kamen von GPT-4o. Das ist die Eigenevaluation von Pangram. Die Seite räumt ein, dass Pangram mit
  «translation-ese» (unnatürlich übersetzten Texten) Mühe hat und dass unklar ist, ob LLM-Übersetzungen als Mensch
  oder KI gelten sollen. Die Sprachliste auf der Knowledge-Hub-Seite (geprüft 2026-07-24) nennt Deutsch.
- **Humanizer:** Der Beitrag von August 2025 (20 Werkzeuge, Eigenmessung) nennt Erkennungsraten von 90,3 % bis 100 %.
  Pangram schreibt, flüssiger umgeschriebener Text werde eher erkannt als grob ausgetauschter. Reste, die bleiben:
  unpassende Synonyme, ungewöhnliche Leerzeichen, dieselbe seltsame Ersetzung mehrfach im Dokument, nicht
  standardmässige Unicode-Zeichen (z. B. schmale Leerzeichen) und die wiederholte Formulierung des Ausgangstextes.
  Das begleitende Papier **DAMAGE** (Masrour, Emi, Spero, arXiv 2501.03437, nur Abstract) analysiert 19 Humanizer
  und trainiert mit Daten-Augmentierung. Es schreibt, viele bestehende Detektoren erkennen Humanizer-Text nicht.
  Pangram verweist ausserdem auf Dritte (Russell u. a.; Jabarian & Imas). Diese Quellen habe ich nicht geöffnet:
  **nur aus Sekundärquelle**.

### 3.3 Robustheit und Fehlalarme

**Krishna u. a. (NeurIPS 2023; DIPPER, 11-Milliarden-Parameter-Paraphrasierer).** Paraphrase umgeht Wasserzeichen,
GPTZero, DetectGPT und den OpenAI-Klassifikator. DetectGPT fiel von 70,3 % auf 4,6 % Genauigkeit bei 1 % Fehlalarm.
Die vorgeschlagene Gegenmassnahme (Anbieter speichert alle Ausgaben und sucht ähnliche) erkannte 80 bis 97 % der
Paraphrasen bei 1 % Fehlalarm, setzt aber einen Anbieter voraus, der seine Ausgaben speichert (nur Abstract).

**RAID (Dugan u. a., ACL 2024).** Über 6 Millionen Texte, 11 Modelle, 8 Domänen, 4 Dekodierstrategien, 11 Angriffe,
12 Detektoren (acht quelloffen, vier kommerziell: GPTZero, Originality, Winston, ZeroGPT). Pangram war nicht dabei.
Befunde (Volltext, gezielt):

- Die 11 Angriffe: Alternative Schreibung (britisch), Artikel löschen, Absätze einfügen, Gross/Klein tauschen,
  **Zero-Width-Space** (U+200B zwischen Zeichen), Leerzeichen zwischen Zeichen, **Homoglyphen** (z. B. kyrillisches «е»),
  Zahlen verwürfeln, **Tippfehler**, Paraphrase (DIPPER-Modell), Synonymtausch.
- «Aktuelle Detektoren lassen sich leicht durch Angriffe täuschen.» Die Wirkung ist je Detektor verschieden: Metrikbasierte
  Detektoren wie Binoculars verlieren bis 36,1 % durch Synonymtausch. Auf Homoglyphen reagierten alle empfindlich ausser
  GPTZero (0,3 % Verlust). Fünf andere verloren im Mittel 40,6 %. Adversarial trainierte Detektoren (RADAR) waren
  robuster. Die Autoren folgern, einen unbekannten Detektor gezielt anzugreifen sei schwierig.
- Scheinbar starke Detektoren können bei kleinen Änderungen der Einstellungen (anderer Generator, Dekodierung,
  Wiederholungsstrafe) von nahezu perfekt auf Totalausfall fallen. Die Autoren raten, Schwellenwerte auf eigenen Daten zu
  kalibrieren.
- Einschränkung: Der Datensatz enthält kaum mehrsprachigen Text (nur Nachrichten in RAID-extra), die Ergebnisse
  gelten also für Englisch. Für Deutsch sagt RAID nichts.

**Liang u. a. (Patterns 2023).** Sieben Detektoren auf 91 TOEFL-Aufsätzen von Nicht-Muttersprachlern und 88 Aufsätzen
von US-Achtklässlern. Fast fehlerfrei bei den US-Aufsätzen, aber im Mittel 61,22 % Fehlalarme bei TOEFL. 19,78 % der
TOEFL-Aufsätze hielten alle sieben für KI, 97,80 % mindestens einer. Die einstimmig als KI eingestuften Aufsätze
hatten signifikant tiefere Perplexität. Weiter:

- Liess man ChatGPT die TOEFL-Aufsätze sprachlich anreichern («Enhance the word choices …»), sank der mittlere
  Fehlalarm von 61,22 % auf 11,77 %. Vereinfachte man US-Aufsätze, stieg er von 5,19 % auf 56,65 %.
- KI-erzeugte Bewerbungsaufsätze wurden zu 100 % erkannt. Nach einer zweiten Runde mit der Anweisung «literarische
  Sprache» nur noch zu 13 %.
- Die Autoren warnen davor, Detektoren in Bildung und Bewertung einzusetzen. Das betrifft perplexitätsbasierte
  Detektoren. Pangram und Binoculars verweisen auf eigene Tests, nach denen sie diese Verzerrung nicht zeigen
  (Pangram: 0 % auf TOEFL; Binoculars: 99,67 % auf einem anderen ESL-Korpus).

### 3.4 Ableitung: Welche legitimen Texteigenschaften machen Texte weniger maschinentypisch?

Die folgenden Punkte sind Folgerungen aus den oben gelesenen Quellen, keine eigenen Messungen. Der Beleg je Punkt ist
benannt. **Hypothese** heisst: plausibel, aber nicht gemessen.

1. **Weniger Nominalstil und Partizipialanhängsel.** Beides ist bei anweisungsgetunten Modellen stark überrepräsentiert
   (Reinhart, Englisch). Es ist zugleich ein klassischer Einfachheitsfehler. Hier fallen Verständlichkeit und
   Detektor-Nebenziel zusammen. Für Deutsch ist die Zahl nicht belegt.
2. **Weniger Marker-Wortschatz und Floskeln.** Modellspezifisch und zeitabhängig (Sun, Kobak, Irrgang). Streichen
   ist sinnvoll als Qualitätsregel, aber kein Garant, weil die Eigenheiten tiefer liegen (Sun: bleiben nach Umschreiben).
3. **Variation im Satzbau statt Schema** (Muñoz-Ortiz, Irrgang). Nur teilweise gestützt (siehe 1.2). Kein
   Verständlichmacher verlangt Variation. Sie ist eine Folge guten Schreibens für einen bestimmten Leser, kein Ziel an sich.
4. **Konkretheit: Namen, Zahlen, Beispiele, eigene Beobachtung und Haltung.** Das senkt die Wahrscheinlichkeit
   generischer Wendungen (Wikipedia: vage Zuschreibungen, fehlende Vergleiche). Ob es einen trainierten Klassifikator
   beeinflusst, ist **Hypothese**. Zusätzlich lässt sich Konkretheit nicht erfinden: Der Skill darf nie Fakten
   hinzudichten (blader/humanizer nennt dieses Risiko selbst).
5. **Lexikalische Vielfalt** (El Attar: Reichhaltigkeitsmasse sind robuste Signale, Englisch). Das ist nicht dasselbe
   wie schwierige Wörter. Der Konflikt mit Einfachheit ist auflösbar, solange man verschiedene, aber geläufige Wörter
   wählt. Für Deutsch ungeprüft.
6. **Echte menschliche Autorschaft und Überarbeitung.** Die de-Wikipedia schreibt, menschliche Überarbeitung könne die
   Merkmale entfernen. GPTZero führt eine Kategorie «mixed» für Mischtexte, die laut eigener Seite schwerer zu beurteilen sind.

**Spannung, die der Entwurf benennen sollte:** Liang u. a. zeigen, dass *einfache* Wortwahl die Perplexität senkt und
Fehlalarme erhöht (US-Aufsätze, Einfach-Variante: 5,19 % auf 56,65 %). Einfachheit ist im Hamburger Modell der
wichtigste Verständlichmacher. Zugleich lässt sich ein perplexitätsbasierter Detektor durch gezielte «literarische»
Aufblähung überlisten. Beides spricht dafür, das Detektor-Nebenziel strikt nachrangig zu halten: Der Skill soll nicht
Wortschatz anheben, um Perplexität zu erhöhen. Das wäre ein Trick und würde die Einfachheit verletzen. Moderne
trainierte Klassifikatoren (Pangram, GPTZero 5) arbeiten nicht mehr mit Perplexität als Hauptmerkmal, daher gilt Liangs
Befund für sie nur eingeschränkt.

**Was fehlt:** Ich fand keine Studie, die zeigt, dass Qualitätsregeln allein einen *von einem LLM geschriebenen* Text
unter die Schwelle eines trainierten Klassifikators bringen. Pangram schreibt im Gegenteil, flüssigere Umschreibungen
würden eher erkannt (Eigenangabe). Sun u. a. zeigen, dass Modellmerkmale ein Umschreiben überleben. Das Nebenziel
ist deshalb als «möglich, nicht zugesichert» zu formulieren. Der Skill sollte keine Zusage machen, und
Detektorwerte sollten nie ein Freigabekriterium sein, auch weil Detektoren Menschentexte falsch einstufen (Liang).

### 3.5 Warum scheitern Tricks?

- **Unsichtbare Zeichen, Homoglyphen, Leerzeichen, Tippfehler.** RAID testet genau diese Angriffe (Zero-Width-Space,
  Homoglyphen, Leerzeichen, Tippfehler). Die Wirkung hängt vom Detektor ab: Homoglyphen drücken fünf von sechs
  verglichenen Detektoren stark, GPTZero kaum. Wer den Detektor nicht kennt, kann die Wirkung nicht vorhersagen.
  RAID sagt das ausdrücklich.
- **Gezielte Gegenmassnahmen existieren und werden trainiert.** Adversarial trainierte Detektoren (RADAR) sind robuster
  (RAID). Pangram trainiert mit Augmentierung gegen Humanizer (DAMAGE, nur Abstract) und nennt Unicode-Auffälligkeiten
  ausdrücklich als Restspur. Dass sich Zeichen leicht normalisieren lassen, ist meine Folgerung, keine geprüfte Aussage.
- **Die Eigenheiten sitzen tiefer als an der Oberfläche.** Sun u. a.: Modellmerkmale überleben Umschreiben und
  Übersetzen. Pangram: Wiederholte Formulierungen des Ausgangstextes bleiben nach dem Humanizer.
- **Der Text wird schlechter.** Pangram beschreibt Humanizer-Ausgaben als Synonymtausch mit Sinnverlust, Unsinnsphrasen
  und Rechtschreibfehlern («recieves»). Das widerspricht jedem Verständlichmacher. Unsichtbare Zeichen und Homoglyphen
  stören ausserdem Suche, Vorlesen und Kopieren (eigene Folgerung).
- **Rüstungswettlauf mit wechselnden Zielen.** Jede Detektorgeneration ändert die Lage. RAID zeigt Totalausfälle schon bei
  kleinen Einstellungsänderungen. Der Katalog aus Abschnitt 2 hat deshalb ein Verfallsdatum.

## 4. Bestehende Skills zur Anregung

Gelesen wurden die Dateien und Seiten, die unten stehen. Zeilen wie «Sterne» sind Momentaufnahmen vom 2026-12-20 (oder
vom Datum der Suchmaschine). Nichts wurde kopiert.

| Skill | Ansatz | Stärken | Schwächen | Lizenz | Lernen |
|---|---|---|---|---|---|
| **blader/humanizer** (GitHub; SKILL.md v5.0.2 gelesen) | Englisch. Überarbeitet KI-klingende Texte. 26 Muster in 6 Kategorien, die stärksten zuerst («Staging statt Aussage», «Rhythmus nach Regel», «Aufblähung», «Formatierung», «Reste», «falscher Leser»). Ablauf: Ganzen Text lesen, überarbeiten, laut lesen, mit Original vergleichen (Zitate zeichengenau, Schlussfolgerung, Zahlen). Stimmprobe nur für Stil. | Vorher-Nachher-Beispiele, Rückvergleich mit dem Original, lässt gute Texte in Ruhe, schwache Muster zählen nur bei Häufung, Stimme aus Probe. README sagt ausdrücklich, es sei «nicht dafür gebaut, KI-Detektoren zu umgehen», und Detektoren schlügen bei den meisten Überarbeitungen weiter an. | Nur Englisch. Kann Fakten hinzufügen (Risiko, selbst genannt). Wirksamkeitsbeleg ist ein Blindvergleich mit KI-Richtern einer Modellfamilie (16 von 16), also schwach. Beruht auf Wikipedia «Signs of AI writing», nicht auf einem Verständlichkeitsmodell. | MIT | Rückvergleich mit dem Original; Stimmprobe als Stilquelle; Gewichtung nach Häufung; ehrliche Aussage zu Detektoren; Risiko erfundener Details. |
| **humanizer-german** (its-a-unixsystem/skills; SKILL.md gelesen) | Deutsch. Lektorat, nicht Erzeugung. Fünf Schritte (erkennen, umschreiben, Kern erhalten, Register halten, Stimme geben). 28 Muster in vier Gruppen (inhaltlich, sprachlich, stilistisch, kommunikativ). Deutsche Besonderheiten: «»-Anführungszeichen, Halbgeviertstrich, Sie/Du-Wechsel, Behördensprech, Anglizismen. | Deutscher Fokus; warnt vor blutleerem «sauberem» Text; Vorher-Nachher-Beispiele; Prozess und Ausgabeformat klar. | Wortlisten, Eigeneinräumung, dass es auf Häufung ankommt. Fordert «Persönlichkeit» ergänzen, was bei Sachtexten zu erfundener Meinung führen kann. Keine empirische Begründung, keine Wirksamkeitsprüfung. Die in der Datei genannte Wikipedia-Adresse («…/Erkennung_KI-Einsatz») lieferte 404. Die Seite heisst heute «Wikipedia:Anzeichen für KI-generierte Inhalte» (CC BY-SA 4.0). | **Keine Lizenz** in der Datei oder auf der Repo-Übersicht genannt (1 Stern, 7 Commits) | Deutsche Musterliste als Vergleichsmenge; Gegenwarnung zu «Persönlichkeit erfinden»; Quellenadresse selbst prüfen. |
| **german-technical-writing** (netresearch; SKILL.md v1.6.3 gelesen, Hauptdatei ohne Referenzdateien) | Deutsch, technische Texte (Tickets, Wikis, Chat). Direkt auf Deutsch schreiben statt übersetzen, danach Satz für Satz prüfen. Regeln zu Verben, Kollokationen, Genus von Lehnwörtern, Register je Textart, Typografie, Rhythmus. Konfliktregel: Sachrichtigkeit und Klarheit vor Kürze und Abwechslung. | Klare Auslöser und Ausschlüsse, Konfliktregel, Register je Artefakt, kompakte Anti-Muster-Tabelle. | Referenzdateien nicht geprüft. Enger Geltungsbereich. Lange, dichte Beschreibung. Der Frontmatter nennt «Lufox Digital GmbH» als Autor, eine Suchmaschinenangabe nannte «Netresearch DTT GmbH» und v1.3.0. | MIT und CC-BY-SA-4.0 (zweifach) | Anglizismen als eigene Fehlerklasse; Register je Textsorte; Konfliktregel analog zu Entwurf 7.2. |
| **stop-slop** (hardikpandya; README gelesen) | Englisch. Regeln gegen Floskeln, Strukturklischees (Binärkontraste, rhetorische Auftakte, falsche Handlung, Passiv) und Satzregeln (keine Em-Dashes, keine Wh-Satzanfänge). Selbstbewertung 1 bis 10 in fünf Achsen (Direktheit, Rhythmus, Vertrauen, Echtheit, Dichte); unter 35/50 überarbeiten. Referenzdateien werden bei Bedarf geladen. | Sehr klar, hohe Verbreitung (rund 19,7 Tsd. Sterne laut Seite), Selbstbewertung als Muster für «beurteilen». | Strenge Verbote (z. B. alle Adverbien) werden nicht begründet. Die Punkteskala hat keine Verankerung. Keine Aussagen zu Detektoren. | MIT | Gestufte Selbstbewertung; Referenzdateien nachladen; aber verankerte Skalen statt freier Punkte. |
| **humanize-german** (gradually.ai, kostenpflichtiges Paket; Verkaufsseite gelesen) | Deutsch. Paket aus vier deutschen Skills (humanize-german, german-text-checker, german-quotation-marks, swiss-german-text-checker) plus vier englischen. 35 feste Regeln, Python-Skript für deterministische Bereinigung unsichtbarer Unicode-Zeichen und Zahlenformate, Neuaufbau von Satzstruktur und Absatzrhythmus aus einer Inhaltskarte statt Synonymtausch. | Trennt Prüfen von Umschreiben; schützt URLs, Zahlen, Zitate; Schweizer Variante. | Geschlossen. Die Verkaufsseite belegt keine Wirksamkeit. Nicht prüfbar, ohne zu kaufen. | **Proprietär** (nur eigene Nutzung, kein Weiterverkauf) | Zeigt, dass Unicode-Bereinigung (Entfernen) als Hygiene gilt, das Gegenteil eines Tricks. Konkurrenz im Schweizer Segment. Quelltext nicht gesehen, nicht kopierbar. |

**Weitere in Suchtreffern genannte Skills, nicht geöffnet (unbestätigt):** «Vermenschlichen» (TypingMind), bx-humanize-de
(claudskills.com), marmbiz/humanizer-de (nur Sekundärangabe, keine Adresse gefunden), lanxkk/humanizer.

**Befund zu bestehenden Skills (gesamt):** Alle gelesenen Skills sind Mustersammlungen mit Vorher-Nachher-Beispielen. Keiner
erwähnt ein Verständlichkeitsmodell. Keiner legt eine Wirksamkeitsprüfung vor, die über Einzelbeobachtungen oder
KI-Richter hinausgeht. Das stützt die Abgrenzung im Entwurf (Abschnitt 1). Der Entwurf nennt humanizer-german «einen
DE-Zweig von blader/humanizer». Das ist in keiner geöffneten Quelle belegt (siehe Abschnitt 7).

## 5. Frei nutzbare KI-Detektoren für deutsche Texte

**Vorgehen:** Seiten wurden mit einem Abrufwerkzeug gelesen. Es wurde **kein Text eingereicht** und kein Automatisierungsversuch
unternommen. Das Abrufwerkzeug sieht keine JavaScript-Hürden. «Captcha: nicht erwähnt» heisst also nur, dass die Seite es
nicht im Text nennt. Prüfen Sie die Nutzungsbedingungen, bevor Sie Zugänge automatisieren.

| Detektor | Deutsch | Gratis-Kontingent | Login | Captcha | API | Zeichenlimit | Status |
|---|---|---|---|---|---|---|---|
| **Pangram** | Ja (Sprachliste mit 24 Sprachen, geprüft 2026-07-24; Eigenevaluation 99,85 %) | Startseite: 20 Gratis-Credits täglich in den Widgets, laut FAQ «nach Anmeldung für den Gratis-Plan». Die Preisseite listet keinen Gratis-Tarif, nur 7 Tage Test des Plans «Individual» (20 USD/Monat). Die Angaben widersprechen sich. | Ja (Anmeldung laut FAQ) | nicht erwähnt | Kostenpflichtig: 0,05 USD je 100 Wörter. Der Individual-Plan enthält 10 USD API-Guthaben/Monat, der Test nicht. | nicht genannt | gelesen (Startseite, Preisseite, Sprachseite, Blog) |
| **GPTZero** | Ja (Sprachwahl «Deutsch», FAQ: «voll unterstützt») | Startseite: Eingabefeld «0/10'000 Zeichen». Darüber nötig: kostenloses Konto. | Unter 10'000 Zeichen nicht ausdrücklich verlangt | nicht erwähnt | Preisseite nennt keine Preise («View Pricing», «Contact Sales») | 10'000 (Startseite) | gelesen |
| **ZeroGPT** | Ja (Deutsch im Sprachmenü; Genauigkeit nicht belegt) | Eingabefeld «0/15'000 Zeichen»; ob Gratis-Limit, ist nicht gesagt | nicht angegeben | nicht erwähnt | Ja, kostenpflichtig («Get API access»); Preise nicht gelesen. **Nutzungsbedingungen:** automatisierter Zugriff nur über die API, Scraping und nicht freigegebene automatische Systeme verboten | 15'000 | gelesen (Startseite, Nutzungsbedingungen) |
| **Sapling** | Ja (erkennt 16 Sprachen automatisch, eigene Seite /de/ki-detektor) | 5'000 Zeichen je Prüfung, 10 Prüfungen pro Tag. Pro: 100'000 Zeichen, 250 Prüfungen/Tag | Nein für die Website. Konto fügt Verlauf hinzu. | nicht erwähnt | Nur gegen Bezahlung: 5 USD je 1 Mio. Zeichen, Mindestumsatz 5 USD. Der kostenlose Test-Schlüssel schliesst den Detektor aus. | 5'000 (gratis) | gelesen (Detektorseite, API-Preisseite); Nutzungsbedingungen: Seite lieferte 404, nicht geprüft |
| **Phrasly** | Ja (Deutsch, Englisch, Spanisch, Französisch) | «Unbegrenzt» mit Gratis-Konto, keine Kreditkarte | Ja | nicht erwähnt | «Business AI Detection API» genannt, ohne Preis | kein Limit genannt; Mindestlänge etwa 30 Wörter | gelesen |
| **Scribbr (de)** | Gratis-Detektor nur Englisch. Deutsch nur über die kostenpflichtige Plagiatsprüfung. | 500 Wörter je Prüfung. Premium 100'000 Wörter | Nein | nicht erwähnt | nicht genannt | 500 Wörter | gelesen. Anbieter der Technik ist nicht benannt. |
| **Copyleaks** | Ja (laut Suchtreffer auf die Dokumentation: über 30 Sprachen inkl. Deutsch) | Laut Suchtreffer 25'000 Zeichen gratis, Konto bringt mehr. Gratis-API-Test: **unbestätigt** | unbekannt | unbekannt | REST-API vorhanden (laut Dokumentation, Suchtreffer); Preise nicht gelesen | 25'000 (laut Suchtreffer) | **nur aus Sekundärquelle**: Seite und Preisseite lieferten 403, die Dokumentation 404 |
| **Originality.ai** | Unbestätigt: Die Seite nennt keine Sprachliste. «5.0 erkennt mehrsprachigen Text automatisch.» Die Sprachlinks sind Website-Sprachen. | Ein erster Gratis-Scan ohne Konto, 100 Credits je Konto. Die Preisseite widerspricht sich (10'000 Wörter einmalig gegen 3 Scans/Tag mit 60 Credits). | Nein für den ersten Scan | **Ja: reCAPTCHA** (laut Seite) | Nur im Enterprise-Plan (136,58 USD/Monat bei Jahreszahlung), kein eigener Preis genannt | Mindestens 100 Wörter | gelesen |
| **Winston AI** | Ja (23 Sprachen, Deutsch genannt) | Gratis-Konto ohne Kreditkarte, Limits nicht genannt | Ja | nicht erwähnt | Ja (AI-Text, Bild, Plagiat), ohne Preis und Limits | nicht genannt | gelesen (Startseite) |
| **QuillBot** | unbekannt | unbekannt | unbekannt | unbekannt | unbekannt | unbekannt | **unbestätigt**: Seite lieferte 403 |

Nicht untersucht: Grammarly, Undetectable AI, Smodin, ein deutscher Spezialanbieter. Die Liste ist daher nicht vollständig.

**Welche Detektoren sich ohne Login automatisiert testen lassen (Befund aus den Seiten, nicht ausprobiert):**

- **Ohne Login nutzbar laut Seite:** Sapling (Website, 10 Prüfungen/Tag, 5'000 Zeichen), GPTZero (bis 10'000 Zeichen, Login nicht ausdrücklich verlangt), ZeroGPT (nicht ausdrücklich). Originality (erster Scan) und Scribbr (nur Englisch) scheiden aus: reCAPTCHA bzw. kein Deutsch.
- **Rechtlich heikel:** ZeroGPT verbietet automatisierten Zugriff ausserhalb der API ausdrücklich. Die Nutzungsbedingungen von Sapling und GPTZero habe ich nicht gelesen. Empfehlung: Automatisierte Messreihen nur über die offiziellen APIs fahren.
- **Mit Login oder Konto:** Pangram, Phrasly, Winston.
- **Realistischster automatisierter Weg:** Sapling-API (Mindestumsatz 5 USD, 5 USD je 1 Mio. Zeichen) und Pangram-API (0,05 USD je 100 Wörter, d. h. ein 500-Wörter-Text kostet etwa 0,25 USD). GPTZero und ZeroGPT bieten APIs gegen Bezahlung, Preise nicht ermittelt.
- Eine handgeführte Prüfung (Text einfügen, Ergebnis ablesen) mit GPTZero, Sapling und Pangram bleibt ohne API möglich.
- **Ehrlichkeit der Messung:** Detektorwerte schwanken von Detektor zu Detektor (RAID) und sind für Deutsch kaum unabhängig geprüft. Ergebnisse sollten pro Detektor getrennt, mit Datum, Version und Textlänge, ohne Mittelwertbildung berichtet werden. Einzelwerte sind keine Zusicherung.

## 6. Literaturverzeichnis

Status: **gelesen** (mit Umfang), **nur aus Sekundärquelle**, **unbestätigt**. Abruf aller URLs am 2026-12-20.

### Studien

1. Baumartz, D., Konca, M., Mehler, A., Bagci, M., Voll, F., Weinbrenner, Q. (2026): *Coh-Metrix for German: Development, Validation, and Cross-Linguistic Evaluation of a Multilevel Text Analysis Resource*. arXiv:2612.02824. https://arxiv.org/abs/2612.02824 — **gelesen (nur Abstract)**.
2. Dugan, L., Hwang, A., Trhlik, F., Ludan, J. M., Zhu, A., Xu, H., Ippolito, D., Callison-Burch, C. (2024): *RAID: A Shared Benchmark for Robust Evaluation of Machine-Generated Text Detectors*. ACL 2024; arXiv:2405.07940. https://arxiv.org/abs/2405.07940 — **gelesen (Volltext, gezielt)**. Die Venue «ACL 2024» stammt aus meinem Vorwissen, nicht aus einer geöffneten Seite: unbestätigt.
3. El Attar, Y., Dönmez, E., Maurer, M., Falenska, A. (2026): *A Systematic Analysis of Linguistic Features in AI-Generated English Text Detection Across Domains and Models*. arXiv:2606.04177. https://arxiv.org/abs/2606.04177 — **gelesen (nur Abstract)**.
4. Hans, A., Schwarzschild, A., Cherepanova, V., Kazemi, H., Saha, A., Goldblum, M., Geiping, J., Goldstein, T. (2024): *Spotting LLMs With Binoculars: Zero-Shot Detection of Machine-Generated Text*. arXiv:2401.12070. https://arxiv.org/abs/2401.12070 — **gelesen (Abstract; Volltext gezielt)**. Venue (ICML 2024): unbestätigt.
5. Irrgang, V., Solopova, V., Zeiler, S., Nickel, R., Kolossa, D. (2024): *Features and Detectability of German Texts Generated with Large Language Models*. In: Proceedings of KONVENS 2024. https://aclanthology.org/2024.konvens-main.27/ — **gelesen (Volltext, gezielt)**. Die Autorenreihenfolge folgt der PDF-Titelseite. Der Seitenbereich wurde nicht geprüft.
6. Juzek, T. S., Ward, Z. B. (2025): *Why Does ChatGPT «Delve» So Much? Exploring the Sources of Lexical Overrepresentation in Large Language Models*. COLING 2025; arXiv:2412.11385. https://arxiv.org/abs/2412.11385 — **gelesen (nur Abstract)**.
7. Kobak, D., González-Márquez, R., Horvát, E.-Á., Lause, J. (2025): *Delving into LLM-assisted writing in biomedical publications through excess vocabulary*. Science Advances (2. Juli 2025 laut arXiv-Seite); arXiv:2406.07016. https://arxiv.org/abs/2406.07016 — **gelesen (Abstract-Seite und Volltext, gezielt)**. Band und Seitenzahlen: unbestätigt.
8. Krishna, K., Song, Y., Karpinska, M., Wieting, J., Iyyer, M. (2023): *Paraphrasing evades detectors of AI-generated text, but retrieval is an effective defense*. NeurIPS 2023; arXiv:2303.13408. https://arxiv.org/abs/2303.13408 — **gelesen (nur Abstract)**.
9. Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., Zou, J. (2023): *GPT detectors are biased against non-native English writers*. Patterns (Cell Press, 2023; laut arXiv-Fassung); arXiv:2304.02819. https://arxiv.org/abs/2304.02819 — **gelesen (Abstract; Volltext, gezielt)**. Die arXiv-Fassung verweist auf die Patterns-Version; Band und Seiten: unbestätigt.
10. Masrour, E., Emi, B., Spero, M. (2025): *DAMAGE: Detecting Adversarially Modified AI Generated Text*. arXiv:2501.03437. https://arxiv.org/abs/2501.03437 — **gelesen (nur Abstract)**.
11. Mitchell, E., Lee, Y., Khazatsky, A., Manning, C. D., Finn, C. (2023): *DetectGPT: Zero-Shot Machine-Generated Text Detection using Probability Curvature*. arXiv:2301.11305. https://arxiv.org/abs/2301.11305 — **gelesen (nur Abstract)**. Venue (ICML 2023): unbestätigt.
12. Muñoz-Ortiz, A., Gómez-Rodríguez, C., Vilares, D. (2023): *Contrasting Linguistic Patterns in Human and LLM-Generated News Text*. arXiv:2308.09067. https://arxiv.org/abs/2308.09067 — **gelesen (nur Abstract)**.
13. Emi, B., Spero, M. (2024): *Technical Report on the Pangram AI-Generated Text Classifier*. arXiv:2402.14873 (v3, 29. Juli 2024). https://arxiv.org/abs/2402.14873 — **gelesen (Abstract; Volltext, gezielt)**. Anbieterbericht, nicht peer-reviewt.
14. Reinhart, A., Markey, B., Laudenbach, M., Pantusen, K., Yurko, R., Weinberg, G., Brown, D. W. (2025): *Do LLMs write like humans? Variation in grammatical and rhetorical styles*. PNAS, DOI 10.1073/pnas.2422455122; arXiv:2410.16107. https://arxiv.org/abs/2410.16107 — **gelesen (Abstract-Seite und Volltext der arXiv-Fassung v2, gezielt; das PDF trägt den Vermerk «DRAFT», Zahlen können in der PNAS-Endfassung abweichen)**. Journal und DOI bestätigt über eine Mitteilung der Carnegie Mellon University (https://www.cmu.edu/dietrich/news/news-stories/2025/large-language-models-writing-text). Band 122, Heft 8, 25. Februar 2025: **nur aus Sekundärquelle** (Suchergebnis), PNAS-Seite lieferte 403.
15. Sun, M., Yin, Y., Xu, Z., Kolter, J. Z., Liu, Z. (2025): *Idiosyncrasies in Large Language Models*. ICML 2025; arXiv:2502.12150. https://arxiv.org/abs/2502.12150 — **gelesen (nur Abstract)**.
16. Verma, V., Fleisig, E., Tomlin, N., Klein, D. (2024): *Ghostbuster: Detecting Text Ghostwritten by Large Language Models*. NAACL 2024; arXiv:2305.15047. https://arxiv.org/abs/2305.15047 — **gelesen (nur Abstract)**.
17. Adam, G. A., Cui, A., Thomas, E., Napier, E., Shmatko, N., Gao, Y., Chen, Z., Schnell, J., Tian, J. J., Dronavalli, A., Tian, E., Lee, D. (2026): *GPTZero: Robust Detection of LLM-Generated Texts*. arXiv:2602.13042. https://arxiv.org/abs/2602.13042 — **gelesen (nur Abstract)**. Anbieterbericht.

### Beobachtungssammlungen und Auswertungen

18. Wikipedia (en): *Signs of AI writing*. Seite im Projektnamensraum («Wikipedia:Signs of AI writing»). https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing — **gelesen (zwei Drittel; das letzte Drittel, ab Zeichen 200'000, nicht)**. Community-Essay, nicht empirisch. Wortlaut zu Em-Dash-Abschnitt und Teaser-Mustern wurde nicht gelesen.
19. Wikipedia (de): *Anzeichen für KI-generierte Inhalte*. https://de.wikipedia.org/wiki/Wikipedia:Anzeichen_für_KI-generierte_Inhalte — **gelesen (vollständig, über Abrufwerkzeug)**. Lizenz laut Seite CC BY-SA 4.0.
20. Lohrer, B. / korrektur.de (2026-12-04): *Überschusswörter seit ChatGPT: Studie mit 35.937 Abstracts*. https://korrektur.de/ki-ueberschusswortschatz-statistik — **gelesen**. Blogstudie, nicht peer-reviewt, Anbieter ist ein Korrekturdienst.

### Detektor-Anbieterseiten

21. Pangram Labs: Blog *multilingual v2*. https://pangram.com/blog/pangram-multilingual-v2 — **gelesen**. Eigenangaben.
22. Pangram Labs: *What languages does Pangram work on*. https://www.pangram.com/knowledge-hub/what-languages-does-pangram-work-on — **gelesen**.
23. Pangram Labs: *humanizers aug 25*. https://www.pangram.com/blog/humanizers-aug-25 — **gelesen**. Eigenmessung.
24. Pangram Labs: *what is a humanizer*. https://www.pangram.com/blog/what-is-a-humanizer — **gelesen**.
25. Pangram Labs: Startseite und Preisseite. https://www.pangram.com/ , https://www.pangram.com/pricing — **gelesen**.
26. GPTZero: *how ai detectors work*. https://gptzero.me/news/how-ai-detectors-work — **gelesen**.
27. GPTZero: *perplexity and burstiness what is it* (2023-03-01, mit Nachtrag Herbst 2023). https://gptzero.me/news/perplexity-and-burstiness-what-is-it/ — **gelesen**.
28. GPTZero: Startseite und Preisseite. https://gptzero.me/ , https://gptzero.me/pricing — **gelesen**.
29. ZeroGPT: Startseite und Nutzungsbedingungen. https://www.zerogpt.com/ , https://www.zerogpt.com/terms-of-use — **gelesen**. Die Nutzungsbedingungen unter /terms-of-service waren ein anderer Inhalt.
30. Sapling: *AI Content Detector* und API-Preise. https://sapling.ai/ai-content-detector , https://sapling.ai/docs/api/pricing/ — **gelesen**. Nutzungsbedingungen: nicht erreichbar (404).
31. Phrasly: *AI Detector*. https://phrasly.ai/ai-detector — **gelesen**.
32. Scribbr (de): *AI-Detector*. https://www.scribbr.de/ai-detector/ — **gelesen**.
33. Originality.ai: *AI Checker* und Preise. https://originality.ai/ai-checker , https://originality.ai/pricing — **gelesen**.
34. Winston AI: Startseite. https://gowinston.ai/ — **gelesen**.
35. Copyleaks: https://copyleaks.com/ai-content-detector , https://copyleaks.com/pricing , Dokumentation https://docs.copyleaks.com/concepts/products/ai-text-detection-api.md — **nur aus Sekundärquelle** (Suchtreffer; Seiten 403 bzw. 404).
36. QuillBot: https://quillbot.com/ai-content-detector — **unbestätigt** (403).
37. Russell u. a.; Jabarian & Imas (von Pangram zitiert): nicht geöffnet, **nur aus Sekundärquelle**.

### Skills

38. blader/humanizer. https://github.com/blader/humanizer , https://raw.githubusercontent.com/blader/humanizer/main/SKILL.md — **gelesen**. MIT.
39. its-a-unixsystem/skills, Ordner humanizer-german. https://github.com/its-a-unixsystem/skills , https://raw.githubusercontent.com/its-a-unixsystem/skills/main/humanizer-german/SKILL.md — **gelesen**. Keine Lizenz genannt.
40. netresearch/german-technical-writing-skill. https://raw.githubusercontent.com/netresearch/german-technical-writing-skill/main/skills/german-technical-writing/SKILL.md — **gelesen (Hauptdatei)**. Lizenzangabe MIT und CC-BY-SA-4.0 laut Datei und Suchtreffer.
41. hardikpandya/stop-slop. https://github.com/hardikpandya/stop-slop — **gelesen (README-Seite)**. MIT.
42. Gradually AI: *humanizer-skills*. https://www.gradually.ai/humanizer-skills/ — **gelesen (Verkaufsseite)**. Proprietär.
43. skills.sh-Eintrag humanizer-german, Sicherheitsprüfungen (März und Mai 2026) — **nur aus Sekundärquelle** (Suchtreffer).

## 7. Wo die Quellen dem Entwurf widersprechen oder ihn einschränken

1. **«humanizer-german, ein DE-Zweig von blader/humanizer» (Entwurf, Abschnitt 1):** Keine geöffnete Quelle belegt eine Fork-Beziehung. humanizer-german liegt in einer Sammlung («Various Claude skills»), nennt Wikipedia als Grundlage und hat 28 statt 26 Muster. Eine Suchtreffer-Seite spricht von getrennten Projekten. Formulierung im Entwurf ändern oder streichen.
2. **Satzlängen als KI-Merkmal:** Die gestützte Aussage ist enger. Reinhart (PNAS) findet dichten Nominalstil und Partizipialsätze. Muñoz-Ortiz findet grössere Streuung der Satzlängen bei Menschen (Englisch). Coh-Metrix für Deutsch findet bei KI-ähnlichen Texten *kürzere* Sätze. Der Katalog darf «gleichförmige Satzlängen» nicht als gesicherte Tatsache führen.
3. **«Das Nebenziel erreicht der Skill über echte Qualität» (Ziele, Punkt 9):** Dafür fand ich keinen Beleg. Perplexitätsbasierte Detektoren reagieren auf reichere Wortwahl (Liang), aber das ist zugleich ein Bypass-Verfahren und kollidiert mit Einfachheit. Moderne Klassifikatoren erkennen laut Anbieter auch gut umgeschriebene Texte, und Modelleigenheiten überleben Umschreiben (Sun). Formulieren: «möglich, nicht zugesichert».
4. **«Getestet wird mit frei zugänglichen Detektoren (Pangram, Phrasly, GPTZero u. a.)»:** Pangram hat laut Preisseite keinen Gratis-Tarif (die Startseite nennt 20 Gratis-Credits mit Anmeldung), Phrasly verlangt ein Konto. ZeroGPT verbietet automatisierten Zugriff ausserhalb seiner API. Für Messreihen kommen die kostenpflichtigen APIs in Betracht (Sapling, Pangram).
5. **GPTZero «Perplexität und Burstiness» (Auftrag und gängige Darstellung):** Laut GPTZero selbst seit Herbst 2023 nicht mehr die Erkennungsgrundlage. Die Begriffe bleiben als Erklärmodell auf der Seite.
6. **Deutsche KI-Muster:** Die einzige peer-reviewte deutsche Studie (Irrgang u. a.) nutzt Modelle von 2023 und belegt andere Merkmale als die Wortlisten der Skills (Wiederholung, Satzähnlichkeit, Fremdwörter, Diskursmarker). Die Listen mit «facettenreich», «nahtlos», «ganzheitlich», «eintauchen» stützen sich auf Praxisangaben. Für «ganzheitlich» fand ich gar keinen Beleg. Der Entwurf verlangt «keine Behauptungen über Häufigkeiten ohne Beleg». Das ist mit diesem Stand nur durch Belegstufen im Katalog einzuhalten.
7. **Wikipedia-Lizenz (Entwurf 7.2):** Die de-Seite ist laut ihrem Hinweis CC BY-SA 4.0. Den Lizenzhinweis der en-Seite habe ich nicht gelesen. Die Entscheidung «eigener Katalog, nicht kopiert» bleibt sinnvoll.
8. **«Listen-Look ist ein KI-Merkmal» (Entwurf, Anti-Ziele):** Gestützt (S2), aber die de-Wikipedia sagt, Markdown allein sei kein starkes Signal.
9. **Zeitbindung:** Der Entwurf geht von einem stabilen Katalog aus. Die Quellen belegen Wandel (Wikipedia datiert Abschnitte; Irrgangs Modelle sind alt). Katalog datieren, Muster nach Belegstufe führen und nicht als Fakten über KI.
