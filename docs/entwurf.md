# Entwurf: Skill «slopfrei»

> Arbeitstitel bis 2026-12-20: «verstaendlich-schreiben». Der Name wurde nach Prüfsatz 2 geändert; am Verhalten
> des Skills ändert das nichts. Veröffentlicht am 2026-12-20 unter https://github.com/arbnornika0/slopfrei, auf
> Wunsch des Auftraggebers direkt durch den Entwurfsverfasser (abweichend von 7.1a). Die Abschnitte unten stehen im
> ursprünglichen Wortlaut.

Stand: 2026-12-20 · Status: Entwurf, noch nicht freigegeben

## 1. Absicht und Warum

Ein öffentlicher Agent-Skill auf GitHub, der das **Hamburger Verständlichkeitsmodell**
(Langer, Schulz von Thun, Tausch, 1974) in die Praxis bringt: Agenten schreiben, überarbeiten und
beurteilen damit deutsche Texte.

Das Warum des Auftraggebers: Auch in der KI-Zeit soll es gut lesbare, gute deutsche Sprache geben,
statt dass alles nach «Slop» klingt. Der Skill soll akademisch sauber gebaut sein, so wie ein
führender Kommunikationsfachmann vorgehen würde. Weil er öffentlich wird, gilt der höchste
Qualitätsanspruch.

Der Auftraggeber nutzt ihn selbst für Blogartikel, für Texte seiner AI-Projekte (Web- und
Produkttexte) und für E-Mails. Andere sollen ihn genauso nutzen können.

**Abgrenzung zu bestehenden Skills:** Auf GitHub gibt es «Humanizer»-Skills, auch deutsche
(z. B. humanizer-german, ein DE-Zweig von blader/humanizer). Das sind Listen von KI-Mustern, die man
streicht. Keiner baut auf einem kommunikationswissenschaftlichen Modell auf. Dieser Skill sagt, wie
ein verständlicher Text gebaut ist, und misst es. KI-Muster sind dabei nur ein Baustein.

## 2. Ziele

1. **Schreiben:** Neue Texte entstehen nach dem Optimalprofil des Modells.
2. **Überarbeiten:** Bestehende Texte (eigene oder KI-generierte) werden zum Optimalprofil hin überarbeitet.
3. **Beurteilen:** Jeder Text wird auf den vier Skalen des Modells (−− bis ++) eingestuft, mit
   Begründung je Verständlichmacher und konkreten Verbesserungen.
4. **Leserbezug zuerst:** Vor dem Schreiben klärt der Skill, für wen der Text ist und was diese
   Leser schon wissen.
5. **Keine KI-Muster:** Typische Muster deutscher KI-Texte werden vermieden, als Qualitätsregel
   (sie sind schlechtes Schreiben), nicht als Tarnung.
6. **Schweizer Rechtschreibung** als Standard, umstellbar auf Deutschland/Österreich.
7. **Eigene Stimme, optional:** Wer eigene Texte mitgibt, bekommt ein Stilprofil, das der Skill
   beim Schreiben respektiert.
8. **Nachweis:** Eine veröffentlichte Prüfung zeigt, dass Texte mit dem Skill verständlicher
   sind als ohne.
9. **Nebenziel KI-Detektoren:** Texte mit dem Skill schlagen bei KI-Detektoren (Pangram, Phrasly,
   GPTZero u. a.) möglichst nicht an. Erreicht wird das ausschliesslich über echte Textqualität:
   Leserbezug, Konkretheit, eigene Haltung, natürliche Varianz in Satzbau und Rhythmus, keine
   KI-Muster. Getestet wird mit frei zugänglichen Detektoren, soweit sie automatisiert erreichbar
   sind.

## 3. Nicht-Ziele

- **Keine Detektor-Tricks.** Keine unsichtbaren Zeichen, keine absichtlichen Tippfehler, keine
  ähnlich aussehenden Buchstaben, kein künstliches Verrauschen. Das Nebenziel (Ziel 9) wird nur
  über Qualität erreicht. Bei Konflikt gewinnt immer die Verständlichkeit.
- **Keine Leichte Sprache.** Leichte Sprache ist ein eigenes Regelwerk für Menschen mit
  Lernschwierigkeiten. Die Normen zur *Einfachen* Sprache dienen hier nur als Quelle konkreter
  Regeln für die Dimension Einfachheit, nicht als Zielregister.
- **Nur Deutsch.** Keine anderen Sprachen.
- **Keine Literatur.** Kein Roman, keine Lyrik. Ziel sind Sachtexte: Blog, Web und Produkt, E-Mail,
  allgemeine Gebrauchstexte.
- **Keine App, keine externe API.** Der Skill ist Text plus ein optionales Skript.

## 4. Anti-Ziele (Fehlschlag, auch wenn es «funktioniert»)

- **Herablassende Einfachheit:** Texte, die für Fachleser kindlich oder platt klingen. Einfachheit
  ist immer relativ zum Leser.
- **Listen-Look:** Gliederung wird als Aufzählungen, Zwischentitel und Fettdruck missverstanden.
  Genau das ist ein KI-Merkmal. Im Modell sind innere Ordnung und äussere Gliederung zwei Teile
  derselben Dimension; die äussere Form macht die Ordnung sichtbar, sie ersetzt sie nicht.
  *(Korrigiert nach Dossier 01: «vor allem die innere Ordnung» ist in den Quellen nicht belegt.)*
- **Erfundene Wissenschaft:** Regeln, Befunde oder Zitate, die dem Modell oder einer Quelle
  zugeschrieben werden, dort aber nicht stehen. Jede Regel muss auf eine Quelle zurückführbar sein.
- **Formelgläubigkeit:** Ein Lesbarkeitswert ersetzt das Urteil. Das Modell beruht auf
  Beurteilung, nicht auf Formeln.
- **Effekthascherei:** Anregende Zusätze als Floskeln («Stell dir vor …», rhetorische Fragen am
  Anfang jedes Absatzes).
- **Einheitsstimme:** Der Skill drückt allen Texten denselben «Skill-Klang» auf. Das wäre nur eine
  neue Form von Slop.
- **Aufblähen:** Texte werden durch die Überarbeitung standardmässig länger.

## 5. Rahmenbedingungen

- **Format:** Offener Agent-Skill-Standard (SKILL.md mit Frontmatter `name` und `description`).
  `name` in Kleinbuchstaben und Bindestrichen, höchstens 64 Zeichen, ohne «claude» oder «anthropic».
  Der Hauptteil von SKILL.md bleibt unter 500 Zeilen (Anthropic, «Skill authoring best
  practices»). Nachschlagedateien liegen eine Ebene tief und werden aus SKILL.md direkt verlinkt.
- **Läuft überall:** Claude Code, claude.ai und andere Agenten mit SKILL.md-Unterstützung. Der
  Skill muss ohne Codeausführung vollständig funktionieren. Das Skript ist eine Ergänzung.
- **Skript:** Python 3, nur Standardbibliothek, keine Abhängigkeiten.
- **Sprache aller Dateien:** Deutsch, Schweizer Rechtschreibung (ss statt ß, «Guillemets»,
  Tausender mit geschütztem Leerschlag nach den Schreibweisungen des Bundes, Apostroph als
  verbreitete Praxis zulässig, im Text konsistent). *(Korrigiert nach Dossier 02, Abschnitt 7.3.)*
- **Quellenlage:**
  - Das Originalwerk (Langer, Schulz von Thun, Tausch: *Sich verständlich ausdrücken*, Reinhardt)
    ist nicht frei zugänglich. Frei zugänglich sind akademische Sekundärquellen, z. B. Tergan &
    Mandl (1983), Lutz (trans-kom 10/3), Lehrmaterial der Universität Wien und der HU Berlin.
  - DIN ISO 24495-1:2024-03 und DIN 8581-1:2024-05 sind kostenpflichtig. Ihr Wortlaut darf nicht
    im Repo stehen. Regeln werden nur sinngemäss und mit Quellenangabe übernommen, und nur aus
    Quellen, die tatsächlich gelesen wurden.
  - Keine langen wörtlichen Zitate aus urheberrechtlich geschützten Werken im öffentlichen Repo.
  - Jede Quellenangabe wird vor der Veröffentlichung überprüft (Autor, Jahr, Titel, Fundstelle).
    Was nicht überprüft ist, wird als unbestätigt markiert oder gestrichen.
- **Ehrlichkeit:** KI-Beurteiler werden als KI-Beurteiler bezeichnet, nie als Menschen.

## 6. Ansätze

### 6.1 Theoretische Breite (entschieden: B)

- **A: Rein das Hamburger Modell.** Am klarsten, aber die bekannte Kritik bleibt offen: Das Modell
  bewertet nur Textmerkmale und bezieht das Vorwissen der Leser kaum ein. Zudem ist es theoretisch
  schwach begründet.
- **B: Das Hamburger Modell als Rückgrat, gezielt ergänzt (gewählt).** Die vier
  Verständlichmacher bleiben Struktur und Massstab. Drei Ergänzungen, jede mit Quelle und einem der
  vier Verständlichmacher zugeordnet (bzw. dem Leserbezug als Vorstufe):
  1. Leserbezug und Vorwissen aus der kognitiven Verständlichkeitsforschung (Groeben;
     Christmann & Groeben)
  2. Konkrete Regeln aus DIN ISO 24495-1 und DIN 8581-1 (Einfache Sprache)
  3. Ein Katalog deutscher KI-Muster
- Verworfen: mehrere Modelle gleichrangig nebeneinander. Das verwässert das Hamburger Modell, das
  der Auftraggeber ausdrücklich respektieren will.

### 6.2 Bauweise (entschieden: B)

- **A: Alles in einer SKILL.md.** Auf GitHub leicht zu lesen, aber weit über 500 Zeilen. Der Agent
  lädt immer alles, Regeln verlieren Gewicht, die Pflege ist mühsam.
- **B: Schlanker Ablauf mit Nachschlagewerk, Messung und Prüfung (gewählt).** Siehe Abschnitt 7.
- **C: Mehrere Skills als Paket** (Schreiben, Prüfen, Stimme). Die Modellregeln stünden dreifach
  im Paket, die Installation wäre umständlicher, und als Plugin liefe das Paket nur in Claude Code.

## 7. Entscheidungen zur Umsetzung

### 7.1 Vom Auftraggeber entschieden

- Theorie: Ansatz 6.1 B. Bauweise: Ansatz 6.2 B.
- Veröffentlichung als Skill auf GitHub, höchster Qualitätsanspruch, akademisches Vorgehen.
- Schweizer Rechtschreibung als Standard.
- Ziel ist Textqualität nach dem Modell. Nicht anschlagen bei KI-Detektoren ist der erwünschte
  Nebeneffekt (Nachtrag 2026-12-20: «das wäre maximal das perfekte Produkt»).
- Einsatz: Blogartikel, Texte für AI-Projekte, E-Mails.
- Andere Skills dürfen als Anregung dienen, die akademische Grundlage hat Vorrang.
- **Kein Mensch im Ablauf.** Alle Entscheidungen trifft der Bauende. Beurteilt wird nur durch
  KI-Beurteiler.

### 7.1a Vom Bauenden entschieden, weil der Auftraggeber es offenliess

- **Lizenz:** MIT.
- **Freigabe:** Der Skill gilt erst als fertig, wenn die Schlussmessung am eingefrorenen Prüfsatz
  eine klare Verbesserung zeigt, mindestens bei Einfachheit und Gliederung, ohne Verlust bei
  Kürze/Prägnanz. Die Zahlen stehen ungeschönt in der README.
- **Veröffentlichung auf GitHub** macht der Auftraggeber selbst. Der Bauende bereitet das Repo
  lokal vor.

#### Freigabekriterium, angepasst nach Entwicklungsrunde 1 und vor jedem Blick auf den Prüfsatz

**Grund:** In Runde 1 lag schon die Grundlinie ohne Skill (Opus) bei Gliederung +1.89 und
Einfachheit +1.44, also bereits im Zielband des Optimalprofils (+1 bis +2). Eine «klare
Verbesserung» bei diesen beiden Massen kann eine Skala mit Obergrenze +2 dort kaum zeigen
(Deckeneffekt). Das ursprüngliche Kriterium war damit für einen starken Schreiber nicht prüfbar.
Es wird ersetzt, bevor der Prüfsatz läuft. Der Prüfsatz selbst bleibt unverändert.

**Neue Schlussmessung:** Prüfsatz H1 bis H6, zwei Schreibermodelle (Opus als starker, Haiku als
schwächerer Schreiber), je ohne und mit Skill, also 24 Texte. Drei Beurteiler auf Sonnet beurteilen
alle 24 Texte blind und gemischt.

**Der Skill gilt als freigegeben, wenn über beide Schreiber gemittelt gilt:**

1. Mit Skill liegt jeder der vier Verständlichmacher im Optimalprofil oder näher daran als ohne
   Skill (Abstand zum Optimalprofil mit Skill ≤ ohne Skill).
2. Treue zum Material mit Skill ≥ ohne Skill, und kein Text mit Skill erhält von der Mehrheit der
   Beurteiler Treue 0.
3. Gesamturteil mit Skill höher als ohne Skill, für jeden der beiden Schreiber, und in mindestens
   4 der 6 Aufgaben je Schreiber nicht tiefer.
4. KI-Anmutung mit Skill tiefer als ohne Skill.
5. Kürze/Prägnanz mit Skill nicht unter 0 im Mittel (kein Aufblähen).

Zusätzlich wird für den schwächeren Schreiber getrennt berichtet, wie sich Einfachheit und Gliederung
verändern; dort ist kein Deckeneffekt zu erwarten. Alle Zahlen stehen ungeschönt in der README, auch
wenn ein Kriterium verfehlt wird.

#### Ergebnis Prüfsatz 1 (Skill-Fassung `pruefsatz-fassung`, 2026-12-20)

Freigabe **nicht erteilt**: 3 von 5 Kriterien erfüllt. Erfüllt: 1 (Optimalprofil), 2 (Treue 1.86 vs 1.22,
kein Skill-Text mit Treue 0), 5 (Kürze +0.06). Verfehlt: 3 (Gesamturteil Opus 7.89 vs 8.17, Haiku 7.17 vs
7.78; je nur 2 von 6 Aufgaben nicht tiefer) und 4 (KI-Anmutung 2.53 vs 2.50). Daten in
`pruefung/bewertungen/pruefsatz/`.

Hauptursache nach den Begründungen der Beurteiler: Der Skill drosselte die **äussere Gliederung**
(Zwischentitel, Listen, Stichwörter, Hervorhebung) stärker, als das Hamburger Modell es vorsieht
(Schulz von Thun 1975: Absätze, Überschriften, strukturierende Bemerkungen, Hervorhebung wichtiger Stellen
gehören zur Gliederung). Dazu: Handlungsaufforderung ohne Nutzen-Satz, Anrede «Sie» bei jungen Lesern,
Titel-Frage unbeantwortet, eine Überarbeitung, die eine KI-Vorlage kaum veränderte.

#### Prüfsatz 2, festgelegt vor jedem Blick auf seine Aufgaben

Prüfsatz 1 ist jetzt gesehen und zählt ab hier als Entwicklungsdaten. Ein neuer Prüfsatz 2 (H7 bis H12)
wird von einem eigenen Agenten geschrieben, nach denselben Textsorten wie Prüfsatz 1; der Entwurfsverfasser
liest ihn nicht vor der Auswertung. Ablauf, Schreiber, Beurteiler und **Freigabekriterium bleiben unverändert**
(Abschnitt oben, Punkte 1 bis 5). Beide Ergebnisse, Prüfsatz 1 und 2, stehen in der README.

#### Entwicklung zwischen Prüfsatz 1 und 2 (Runden 7 bis 11)

Gesamturteil mit vs ohne Skill (je 3 Beurteiler, 6 Aufgaben; Rauschen der Beurteiler etwa ±0.3):

| Runde | Aufgaben | Opus | Haiku | Änderung davor |
|---|---|---|---|---|
| 7 | H1–H6 | 8.00 vs 7.83 (4/6) | 6.89 vs 7.50 (1/6) | äussere Gliederung nach dem Modell gestärkt |
| 8 | H1–H6 | 7.94 vs 7.78 (5/6) | 7.11 vs 7.56 (3/6) | Streichprobe gegen Füllsätze |
| 9 | H1–H6 | 8.17 vs 7.89 (5/6) | 7.28 vs 7.56 (3/6) | Länge über Leserfragen, Fachwort-Test, Amtsstil |
| 10 | D1–D6 | 7.89 vs 7.56 (4/6) | 7.06 vs 7.44 (2/6) | feste Zeile «Was Sie tun», Schaltfläche zuletzt |
| 11 | D1–D6 | 8.06 vs 7.83 (3/6) | 7.72 vs 7.33 (4/6) | Form nicht mehr als KI-Muster; weniger Lesestoff |

Wichtigster Befund: Die Schnellprüfung der KI-Muster verlangte, «Zwischentitel-Flut, Listen, Fettdruck» bei jedem
Vorkommen zu ersetzen. Das widersprach der äusseren Gliederung des Hamburger Modells und senkte bei Haiku die
Gliederung in jeder Runde (+1.33 bis +1.67 gegen +1.83 bis +1.94 ohne Skill). Seit Runde 11 regelt allein
`textsorten.md` die Form; Haiku-Gliederung +1.78.

Eingefroren für Prüfsatz 2: Skill-Fassung von Runde 11 (Tag `pruefsatz2-fassung`), ohne spätere Änderung.

#### Ergebnis Prüfsatz 2 (Skill-Fassung `pruefsatz2-fassung`, 2026-12-20)

Freigabe **nicht erteilt**: 4 von 5 Kriterien. Erfüllt: 1 (Optimalprofil), 2 (Treue 1.67 vs 1.47), 4 (KI-Anmutung
2.64 vs 2.81), 5 (Kürze +0.39). Verfehlt: 3 (Gesamturteil Opus 7.56 vs 8.11, nicht tiefer in 1 von 6; Haiku 7.22
vs 7.61, nicht tiefer in 2 von 6). Daten in `pruefung/bewertungen/pruefsatz2/`.

Nachträgliche Analyse (beide Prüfsätze, 144 Urteile; keine geprüfte Hypothese): Das Gesamturteil korreliert mit
Gliederung r = 0.59, KI-Anmutung r = −0.49, Einfachheit r = 0.40, Treue nur r = 0.15 (Gesamturteil bei Treue 1:
7.58, bei Treue 2: 7.79). Die Texte ohne Skill liegen schon im Optimalprofil. Die Gewinne der Entwicklungsrunden
bei Opus übertrugen sich nicht; Rezepte wie die feste Zeile «Was Sie tun» wirkten in anderen Textsorten
mechanisch (Überanpassung an Entwicklungsaufgaben).

Entscheid des Entwurfsverfassers: keine weitere Anpassung an Prüfsatz 2. Ergebnis ungeschönt in der README. Eine
weitere Verbesserung bräuchte eine neue Hypothese (etwa eine schlankere Fassung mit weniger Rezepten) und einen
dritten, ungesehenen Prüfsatz.

### 7.2 Vom Entwurfsverfasser vorgeschlagen (korrigierbar)

- **Quellenarbeit zuerst:** Vor SKILL.md und referenz/ steht eine eigene Phase. Sie liest die
  zugänglichen Sekundärquellen und bestätigt oder korrigiert das Optimalprofil, die Merkmale je
  Verständlichmacher und die Befunde in diesem Entwurf. **Widerspricht eine Quelle dem Entwurf,
  gewinnt die Quelle.** Die Abweichung wird in QUELLEN.md festgehalten.
- **Optimalprofil und Leser:** Das Optimalprofil ist das feste Soll. Beurteilt wird immer relativ
  zu den genannten Lesern: «Einfachheit ++» heisst «einfach für diese Leser», nicht «einfach für
  alle». Die Textsorte ändert die äussere Gliederung und die Länge, nicht das Soll-Profil. So
  bleiben herablassende Einfachheit und Einheitsstimme ausgeschlossen, ohne das Modell zu verbiegen.
- **Fragen oder annehmen:** Der Skill fragt nur, wenn er interaktiv läuft *und* die fehlende Angabe
  den Text grundlegend ändern würde (meist: unklar, wer die Leser sind). Sonst nimmt er das
  Plausibelste an und nennt die Annahme in einer Zeile. In nicht interaktiven Abläufen fragt er nie.
- **KI-Muster-Katalog unabhängig:** Eigener Katalog mit eigenen Beispielen. Bestehende
  Humanizer-Repos und die Wikipedia-Seite «Signs of AI writing» werden als verwandte Arbeiten
  genannt, aber nicht kopiert (Lizenz, teils CC BY-SA mit Weitergabepflicht). Keine Behauptungen
  über Häufigkeiten ohne Beleg.
- **Arbeitstitel** `verstaendlich-schreiben` für Skill-Name und Repo.
- **Projektordner:** `~/Documents/projekte/verstaendlich-schreiben/` als Git-Repo. Ob und wann es
  auf GitHub geht, entscheidet der Auftraggeber.
- **Dateistruktur:**

  ```
  SKILL.md                  Ablauf und Kernregeln (< 500 Zeilen)
  referenz/
    hamburger-modell.md     vier Verständlichmacher, ihre Merkmale, Skalen, Optimalprofil, Befunde
    leser-vorwissen.md      Ergänzung 1: Leserbezug (Groeben; Christmann & Groeben)
    einfache-sprache.md     Ergänzung 2: Regeln nach DIN ISO 24495-1 / DIN 8581-1, sinngemäss
    ki-muster.md            Ergänzung 3: deutscher Katalog von KI-Mustern
    textsorten.md           Blog, Web- und Produkttexte, E-Mail
    rechtschreibung.md      Schweiz vs. Deutschland/Österreich
    stimme.md               wie ein Stilprofil aus eigenen Texten entsteht
  skripte/messung.py        messbare Hinweise (siehe unten)
  pruefung/                 Testtexte, Beurteilungsanleitung, Ergebnisse
  README.md                 Deutsch, mit kurzer englischer Zusammenfassung
  QUELLEN.md                alle Quellen, überprüft
  LICENSE
  ```

- **Drei Arbeitsweisen:** schreiben, überarbeiten, beurteilen. Der Skill erkennt die Arbeitsweise
  aus der Anfrage.
- **Ablauf beim Schreiben und Überarbeiten:**
  1. Leser klären (wer, Vorwissen, Ziel des Textes, Textsorte). Fehlt etwas Wesentliches, fragt der
     Skill kurz nach oder nimmt etwas Plausibles an und sagt es.
  2. Inhalt ordnen (innere Ordnung zuerst, äussere Gliederung passend zur Textsorte).
  3. Schreiben bzw. überarbeiten nach den vier Verständlichmachern.
  4. Selbstprüfung: KI-Muster, Rechtschreibvariante, Stimme (falls vorhanden).
  5. Kurzes Verständlichkeitsprofil ausgeben, sofern der Nutzer es nicht abschaltet.
- **Ausgabe beim Beurteilen:** Profil auf den vier Skalen (−− bis ++), je Skala eine Begründung
  mit Textbelegen, die Abweichung vom Optimalprofil und die wirksamsten Verbesserungen zuerst.
- **Optimalprofil**, wie in den Sekundärquellen belegt: Einfachheit hoch (++/+), Gliederung/Ordnung
  hoch (++/+), Kürze/Prägnanz mittel (+/0), Anregende Zusätze mittel (+/0). Einfachheit gilt als
  wichtigster Faktor. *(Korrigiert nach Dossier 01: Der «Laien-Befund» ist in den Quellen nicht
  belegt und entfällt. Dass anregende Zusätze die Gliederung nicht verdrängen dürfen, ist eine
  Konvention der Autoren, keine gemessene Wechselwirkung. Das Stimulanz-Band reicht bis `−`.)*
- **Messskript:** Liefert nur Hinweise für Einfachheit und teilweise Kürze, z. B.
  Satzlängenverteilung, Anteil langer Wörter, Nominalstil-Indikatoren (Häufung von -ung/-heit/-keit),
  Wiener Sachtextformel (Bamberger & Vanecek, 1984, weil für Deutsch entwickelt). Die Ausgabe sagt
  ausdrücklich, dass die Zahlen ein Urteil stützen, es aber nicht ersetzen.
- **Prüfung (Nachweis):**
  - Testsatz aus Texten aller drei Textsorten, darunter typischer KI-Slop, schwache menschliche
    Texte und gute menschliche Texte als Kontrolle.
  - Mehrere unabhängige Beurteiler (frische Agenten), die nur die Beurteilungsanleitung sehen,
    nicht die Schreibregeln, und nicht wissen, welche Fassung mit Skill entstand.
  - Vergleich: dieselbe Aufgabe ohne Skill und mit Skill. Mittelwerte und Streuung je Skala.
  - Ergebnisse und Methode stehen offen in der README, mit dem Hinweis, dass die Beurteiler
    KI-Agenten sind. Menschliche Beurteiler können später ergänzt werden.
  - **Gegen Zirkelschluss:** Die Ankerbeispiele je Skalenstufe entstehen aus den Quellen, *bevor*
    der Skill einen einzigen Text schreibt. Die Beurteiler laufen auf einem anderen Modell als der
    Schreiber. Die Übereinstimmung zwischen den Beurteilern wird berichtet.
  - **Entwicklungs- und Prüfsatz getrennt:** Am Entwicklungssatz wird der Skill verbessert. Der
    Prüfsatz wird vorher eingefroren und erst für die Schlussmessung benutzt.
  - Ein Durchgang läuft ohne Skript, um zu zeigen, dass der Skill auch ohne Codeausführung trägt.
- **Stimme:** Aus mitgegebenen Texten entsteht ein Stilprofil (z. B. typische Satzlänge, Wortwahl,
  Haltung, Anredeform). Es ergänzt das Modell und verdrängt es nicht: Bei Konflikt gewinnt die
  Verständlichkeit, ausser der Nutzer will es anders.

## 7.3 Korrekturen nach der Forschung (2026-12-20)

Die Forschung ging vor; wo eine Quelle dem Entwurf widersprach, gilt die Quelle (Abschnitt 7.2).
Die Dossiers liegen unter `docs/forschung/`. Wichtigste Änderungen:

- Laien-Befund und «vor allem innere Ordnung»: unbelegt, gestrichen (siehe oben).
- Hervorhebungen und Unterstreichungen zeigten in einer Metaanalyse keinen gesicherten Effekt;
  ablenkende «verführerische Details» schaden (Dossier 01, Abschnitt 8.4). Das stützt das Anti-Ziel
  Listen-Look.
- Für Satzlänge gibt es keine belegte Höchstzahl; die Zahlen 25/15 für DIN 8581-1 und die «neun
  Wörter» der dpa sind nicht an der Quelle geprüft (Dossier 02, Abschnitt 4.2). Der Skill nennt
  keine Grenzwerte.
- Den Wortlaut der Normen hat das Projekt nicht eingesehen, nur ihre Inhaltsverzeichnisse. Der Skill
  nennt Normabschnitte nur als «behandelt das Thema».
- humanizer-german ist kein Fork von blader/humanizer und hat keine Lizenz; nichts daraus übernommen.
- Pangram hat keinen freien Zugang ohne Konto; GPTZero nutzt seit Herbst 2023 nicht mehr nur
  Perplexität und «Burstiness». Es gibt keinen Beleg, dass Qualitätsregeln allein KI-Texte unter
  trainierten Detektoren durchbringen: Ziel 9 bleibt «möglich, nicht zugesichert» (Dossier 03).
- Messskript: 4. Wiener Sachtextformel als Gegenprobe ergänzt, «qu» bei der Silbenzählung
  berücksichtigt, Anteil der Sätze über 25 Wörter ergänzt (Dossier 02, Abschnitte 5.1, 5.6, 5.7).

## 8. Dem Bauenden überlassen

- Genauer Wortlaut und Aufbau jeder Datei, solange die Regeln oben gelten.
- Zusammensetzung und Umfang des KI-Muster-Katalogs, belegt mit Beispielen.
- Anzahl der Testtexte und Beurteiler, solange das Ergebnis aussagekräftig ist.
- Wo das Stilprofil gespeichert wird. Es muss Updates des Skills überleben und auch ohne Dateisystem
  (claude.ai) nutzbar sein, z. B. als Text, den der Nutzer aufbewahrt.
- Genaue Formulierung der `description` im Frontmatter. Sie muss bei deutschen Schreib-,
  Überarbeitungs- und Beurteilungsanfragen zuverlässig greifen.
- Gestaltung der README.
