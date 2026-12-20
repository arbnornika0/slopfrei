# Verständlich schreiben

Ein Agent-Skill für deutsche Texte nach dem **Hamburger Verständlichkeitsmodell**. Er schreibt, überarbeitet und
beurteilt Blogartikel, Web- und Produkttexte, E-Mails, Briefe und Anleitungen, in Schweizer, deutscher oder
österreichischer Schreibweise.

Sprachmodelle schreiben flüssig. Ihre Texte sind aber oft übergliedert und voller Floskeln, und sie ergänzen gern
Details, die plausibel klingen, aber nirgends stehen. Dieser Skill setzt ein Modell dagegen, das seit fünfzig
Jahren erprobt ist: Ein Text ist verständlich, wenn er für seine Leser einfach, geordnet, angemessen knapp und mit
Mass anregend ist.

## Was der Skill tut

| Sie geben | Sie bekommen |
|---|---|
| Notizen und einen Auftrag: «Schreib einen Blogartikel für unsere Vereinsmitglieder über …» | einen fertigen Text |
| einen vorhandenen Text: «Mach diesen Brief verständlicher» | eine Überarbeitung, in der Fakten, Fristen und Zahlen unverändert bleiben |
| einen Text mit der Frage «Wie verständlich ist das für …?» | eine Beurteilung auf den vier Skalen des Modells, mit Belegen aus dem Text und den drei wirksamsten Verbesserungen |

Nach einem geschriebenen Text nennt der Skill in höchstens drei Zeilen seine Annahmen, offene Fragen und das
Verständlichkeitsfenster, zum Beispiel `Einfachheit ++ · Gliederung + · Kürze/Prägnanz 0 · Anregende Zusätze +`.
Geht der Text in eine Datei oder einen automatischen Ablauf, liefert er nur den Text.

Zwei Regeln gelten immer. Der Skill schreibt für bestimmte Leser, denn was einfach ist, hängt davon ab, wer liest.
Und er erfindet nichts: Jede Aussage über die Sache stammt aus Ihrem Material. Erklären darf er, etwa ein
Fachwort oder ein Beispiel aus dem Alltag der Leser. Fehlt eine Angabe, ohne die die Leser nicht handeln können,
setzt er `[offen: …]` an ihre Stelle.

## Installation

**Claude Code, als Plugin** (mit Updates):

```
/plugin marketplace add arbnornika0/verstaendlich-schreiben
/plugin install verstaendlich-schreiben@verstaendlich-schreiben
```

**Claude Code, von Hand:** Den Ordner als persönlichen Skill ablegen, dann steht er in allen Projekten bereit.

```
git clone https://github.com/arbnornika0/verstaendlich-schreiben ~/.claude/skills/verstaendlich-schreiben
```

Für ein einzelnes Projekt gehört der Ordner nach `.claude/skills/verstaendlich-schreiben/` im Projekt.

**claude.ai:** Packen Sie die Dateien als ZIP so, dass das Archiv einen Ordner `verstaendlich-schreiben/` mit
`SKILL.md`, `referenz/` und `skripte/` enthält, und laden Sie es unter den Skills hoch
([Anleitung von Anthropic](https://support.claude.com/en/articles/12512180-using-skills-in-claude)). Dafür muss
die Codeausführung eingeschaltet sein. Der Skill selbst braucht keinen Code; das Messskript ist eine Ergänzung.

**Andere Agenten:** `SKILL.md` folgt dem offenen Format [Agent Skills](https://agentskills.io). Laut ihren
Dokumentationen lesen auch OpenAI Codex, GitHub Copilot, Cursor und Gemini CLI solche Ordner; wohin der Ordner
gehört, steht dort.

Danach genügt eine normale Anfrage auf Deutsch. Der Skill springt an, wenn ein deutscher Text geschrieben,
überarbeitet oder beurteilt werden soll.

## Das Modell in Kürze

Inghard Langer, Friedemann Schulz von Thun und Reinhard Tausch liessen ab etwa 1970 an der Universität Hamburg
Fachleute Texte unterschiedlicher Schwierigkeit auf gegensätzlichen Eigenschaftspaaren einschätzen. Eine Faktorenanalyse fasste die Merkmale zu vier
Dimensionen zusammen, den **Verständlichmachern**. Gemessen wird mit geschulten Beurteilern, die jede Dimension
unabhängig voneinander und blind auf einer Skala von `−−` bis `++` einstufen.

| Verständlichmacher | Worum es geht | Ziel |
|---|---|---|
| Einfachheit | geläufige Wörter, kurze Sätze, konkret, Fachwörter erklärt | `++` |
| Gliederung/Ordnung | roter Faden, Wichtiges zuerst; Absätze und Titel machen die Ordnung sichtbar | `++` |
| Kürze/Prägnanz | nichts Überflüssiges, aber auch nicht gedrängt | `+` bis `0` |
| Anregende Zusätze | Beispiele, Vergleiche und direkte Anrede, die den Inhalt tragen | `+` bis `0` |

Bei Kürze und Anregung liegt das Optimum in der Mitte: Ein Telegrammstil ist zu gedrängt, und zu viel Anregung
lenkt vom Wichtigen ab. In den Studien der Autoren fanden 27 % von 602 Lesern die Originaltexte «angenehm zu
lesen», aber 65 % die verbesserten Fassungen; Leser aller Bildungsstufen profitierten etwa gleich viel
(Schulz von Thun 1975). Verständlicher hiess dabei nicht immer kürzer: Nur in etwa 40 % der Fälle wurde der Text
durch die Verbesserung kürzer.

## Was der Skill ergänzt, und warum

Das Modell hat bekannte Schwächen. Es ist rein empirisch gewonnen und theoretisch schwach begründet, es beurteilt
den Text, ohne das Vorwissen der Leser zu berücksichtigen, und es sagt mehr darüber, *was* ein verständlicher Text
hat, als darüber, *wie* man ihn auf Deutsch schreibt (Tergan & Mandl 1983; Christmann 2004; Lutz 2017). Der Skill
behält die vier Verständlichmacher als Gerüst und Massstab und ergänzt an drei Stellen. Jede Ergänzung ist einem
Verständlichmacher zugeordnet und mit Quelle belegt.

1. **Leser zuerst.** Vor jedem Text klärt der Skill, wer liest, was diese Leser schon wissen und was sie danach
   tun sollen. Das folgt der kognitiven Verständlichkeitsforschung (Groeben; Christmann & Groeben) und dem ersten
   Grundsatz der Norm für Einfache Sprache, DIN ISO 24495-1:2024.
2. **Konkrete Regeln für Wort, Satz und Text,** aus der Leseforschung, den Themen von DIN ISO 24495-1 und
   DIN 8581-1 und den Leitfäden der Schweizerischen Bundeskanzlei. Jede Regel trägt ihre Belegstärke: Befund,
   Norm-Thema, Leitfaden oder eigene Ableitung.
3. **Ein Katalog typischer Muster deutscher KI-Texte**, etwa Floskel-Einstiege, Zwischentitel-Flut, «Fazit» unter
   kurzen Texten, Dreierreihen und erfundene Details. Jedes Muster wird gestrichen, weil es gegen einen
   Verständlichmacher verstösst, nicht weil es «nach KI riecht». Grundlage sind Studien zu Sprachmustern von
   Sprachmodellen (für Deutsch Irrgang u. a. 2024, für Englisch Reinhart u. a. 2025) und öffentliche
   Beobachtungssammlungen. Für Deutsch ist die Forschungslage dünn; das steht bei jedem Muster dabei.

Dazu kommen Konventionen für Textsorten, die Rechtschreibung der Schweiz, Deutschlands und Österreichs und auf
Wunsch die eigene Stimme des Nutzers, abgeleitet aus eigenen Texten.

**Was das Projekt nicht gelesen hat:** Die Normtexte von DIN ISO 24495-1, DIN 8581-1 und DIN 5008 sind
kostenpflichtig. Benutzt wurden ihre öffentlichen Inhaltsverzeichnisse und Sekundärquellen; der Skill schreibt
den Normen deshalb keine Regeln zu, die er nicht belegen kann. Mehrere Primärwerke, darunter das Buch von Langer,
Schulz von Thun und Tausch, sind nur über Sekundärquellen belegt. Den Status jeder Quelle nennt
[QUELLEN.md](QUELLEN.md), die Recherche steht in [docs/forschung/](docs/forschung/).

## Nachweis

<!-- ERGEBNISSE -->

## Und KI-Detektoren?

Der Skill ist kein «Humanizer». Er streicht Muster, die typisch für KI-Texte sind, weil sie die Verständlichkeit
verschlechtern, und er erfindet keine Details. Tricks gegen Detektoren lässt er bewusst weg: unsichtbare Zeichen,
absichtliche Fehler, ausgetauschte Synonyme. Sie verschlechtern den Text, und trainierte Detektoren lernen sie
(Masrour u. a. 2025; Dugan u. a. 2024).

**Gemessen haben wir die Wirkung auf Detektoren nicht.** GPTZero und Sapling verbieten in ihren
Nutzungsbedingungen den automatisierten Zugriff, Pangram und andere verlangen ein Konto oder einen bezahlten
API-Schlüssel. Eine Zusage, dass Texte mit dem Skill nicht als KI erkannt werden, gibt es deshalb nicht.

Zwei Befunde sprechen dafür, Detektorwerte nicht zum Massstab zu machen:

- Detektoren irren sich auch bei Menschen. In einer Studie hielten sieben Detektoren im Mittel 61 % der Aufsätze
  von Nicht-Muttersprachlern für KI-Texte. Besonders häufig traf es Texte mit einfacher Wortwahl (Liang u. a. 2023).
  Einfachheit ist aber der wichtigste Verständlichmacher. Neuere trainierte Detektoren wie Pangram melden für
  solche Texte kaum noch Fehlalarme (nach Angaben des Anbieters, Emi & Spero 2024).
- Ob Qualitätsregeln allein einen KI-Text für Detektoren menschlich machen, hat nach unserer Recherche niemand
  untersucht. Der verlässlichste Weg bleibt der einfachste: Ein Text, den Sie selbst überarbeiten und mit eigenem
  Wissen ergänzen, ist auch Ihr Text.

Wer es selbst prüfen will, kann Texte von Hand in einen Detektor einfügen; das erlauben die Anbieter.

## Aufbau

```
SKILL.md                    Ablauf: Leser klären, ordnen, formulieren, prüfen, abgeben; Beurteilen
referenz/
  hamburger-modell.md       Modell, Optimalprofil, Studien, Anker, Kritik
  einfache-sprache.md       Regeln für Wort, Satz und Text mit Belegstärke
  textsorten.md             Blog, Web, E-Mail, Brief, interne Mitteilung, Anleitung, Rechtstext
  ki-muster.md              typische Muster deutscher KI-Texte und was stattdessen hilft
  rechtschreibung.md        Schweiz, Deutschland, Österreich
  stimme.md                 eigene Stimme aus eigenen Texten
skripte/messung.py          Satzlängen, Wiener Sachtextformel, Flesch-Amstad, LIX (nur Hinweise)
pruefung/                   Aufgaben, Texte, Blindbewertungen, Auswertung
docs/                       Entwurf und Forschungsdossiers
QUELLEN.md                  Quellenverzeichnis mit Status
```

Das Messskript braucht nur Python 3 ohne Zusatzpakete: `python3 skripte/messung.py text.md`. Die Tests laufen mit
`python3 -m unittest skripte/test_messung.py`.

## Grenzen

- Der Skill ersetzt keinen Test mit echten Lesern. Seine Beurteilung ist eine Experteneinschätzung, wie das
  Hamburger Modell sie vorsieht; die Norm DIN ISO 24495-1 empfiehlt zusätzlich die Prüfung mit der Zielgruppe.
- Er schreibt Einfache Sprache für ein breites Publikum, keine Leichte Sprache. Für Menschen mit
  Lernschwierigkeiten gelten eigene Regeln (DIN SPEC 33429).
- Rechtlich verbindliche Texte vereinfacht er so, dass ihre Aussage gleich bleibt, und weist auf Stellen hin, die
  eine juristische Prüfung brauchen. Die Prüfung selbst leistet er nicht.

## Mitmachen

Willkommen sind vor allem Beurteilungen durch Menschen (die Anleitung liegt in `pruefung/beurteilungsanleitung.md`),
Quellen zu Österreich, Hinweise aus den Normtexten und neue KI-Muster mit Beleg. Bitte jede neue Regel mit Quelle
und Zuordnung zu einem Verständlichmacher.

## Lizenz

MIT, siehe [LICENSE](LICENSE).

## English summary

*verstaendlich-schreiben* is an Agent Skill for German-language writing based on the Hamburg comprehensibility
model (Langer, Schulz von Thun & Tausch): simplicity, structure, concision and moderate stimulation, judged for a
specific readership. It writes, revises and reviews blog posts, web and product copy, emails, letters and
instructions in Swiss, German or Austrian spelling. The model is extended where research has criticised it:
an explicit reader analysis, concrete word, sentence and text rules from plain-language standards and reading
research, and a catalogue of patterns typical of German AI-generated text, each mapped to one of the four
dimensions. The evidence is documented: a frozen hold-out set, blind ratings by independent AI raters, and every
source with its verification status. Install it in Claude Code with
`/plugin marketplace add arbnornika0/verstaendlich-schreiben`.
