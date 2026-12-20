<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dunkel.png">
    <img src="assets/banner-hell.png" width="100%" alt="slopfrei: Deutsche Texte, die Menschen verstehen. Ein Agent-Skill nach dem Hamburger Verständlichkeitsmodell. Darunter ein Beispiel: Der Satz «Sicherheit ist keine Nebensache, sondern die Grundlage für unsere tägliche Arbeit» ist gestrichen, ebenso «und unversehrt»; stehen bleibt «Damit wir alle gesund nach Hause kommen, führen wir ab März vier Neuerungen ein.»">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/arbnornika0/slopfrei/actions/workflows/pruefen.yml"><img alt="Prüfungen" src="https://img.shields.io/github/actions/workflow/status/arbnornika0/slopfrei/pruefen.yml?branch=main&amp;label=Pr%C3%BCfungen&amp;style=flat-square&amp;labelColor=111111&amp;color=444444"></a>
  <a href="https://github.com/arbnornika0/slopfrei/releases/latest"><img alt="Version" src="https://img.shields.io/github/v/release/arbnornika0/slopfrei?label=Version&amp;style=flat-square&amp;labelColor=111111&amp;color=444444"></a>
  <a href="LICENSE"><img alt="Lizenz: MIT" src="https://img.shields.io/badge/Lizenz-MIT-444444?style=flat-square&amp;labelColor=111111&amp;color=444444"></a>
  <a href="https://agentskills.io"><img alt="Format: Agent Skill" src="https://img.shields.io/badge/Format-Agent%20Skill-444444?style=flat-square&amp;labelColor=111111&amp;color=444444"></a>
  <img alt="Sprache: Deutsch (CH, DE, AT)" src="https://img.shields.io/badge/Sprache-Deutsch%20(CH%2C%20DE%2C%20AT)-444444?style=flat-square&amp;labelColor=111111&amp;color=444444">
</p>

<p align="center">
  <a href="#installation">Installation</a> ·
  <a href="#beispiel">Beispiel</a> ·
  <a href="#das-modell-in-kürze">Das Modell</a> ·
  <a href="#nachweis">Nachweis</a> ·
  <a href="#english-summary">English</a>
</p>

**slopfrei** ist ein Agent-Skill für deutsche Texte nach dem **Hamburger Verständlichkeitsmodell**. Er schreibt,
überarbeitet und beurteilt Blogartikel, Web- und Produkttexte, E-Mails, Briefe und Anleitungen, in Schweizer,
deutscher oder österreichischer Schreibweise.

Sprachmodelle schreiben flüssig. Ihre Texte enthalten aber oft Floskeln, und sie ergänzen gern Details, die
plausibel klingen, aber nirgends stehen. Der Skill setzt ein Modell dagegen, das seit fünfzig Jahren erprobt ist:
Ein Text ist verständlich, wenn er für seine Leser einfach, geordnet, angemessen knapp und mit Mass anregend ist.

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
/plugin marketplace add arbnornika0/slopfrei
/plugin install slopfrei@slopfrei
```

**Claude Code, von Hand:** Den Ordner als persönlichen Skill ablegen, dann steht er in allen Projekten bereit.

```
git clone https://github.com/arbnornika0/slopfrei ~/.claude/skills/slopfrei
```

Für ein einzelnes Projekt gehört der Ordner nach `.claude/skills/slopfrei/` im Projekt.

**claude.ai:** Laden Sie [`slopfrei.zip`](https://github.com/arbnornika0/slopfrei/releases/latest/download/slopfrei.zip)
aus dem neusten Release herunter und laden Sie die Datei unter den Skills hoch
([Anleitung von Anthropic](https://support.claude.com/en/articles/12512180-using-skills-in-claude)). Dafür muss
die Codeausführung eingeschaltet sein. Der Skill selbst braucht keinen Code; das Messskript ist eine Ergänzung.

**Andere Agenten:** `SKILL.md` folgt dem offenen Format [Agent Skills](https://agentskills.io). Laut ihren
Dokumentationen lesen auch OpenAI Codex, GitHub Copilot, Cursor und Gemini CLI solche Ordner; wohin der Ordner
gehört, steht dort.

Danach genügt eine normale Anfrage auf Deutsch. Der Skill springt an, wenn ein deutscher Text geschrieben,
überarbeitet oder beurteilt werden soll.

## Beispiel

Eine Mitteilung an die Mitarbeitenden einer Schreinerei. Links der Entwurf eines Sprachmodells ohne Vorgaben,
rechts die Überarbeitung mit slopfrei. Beide Texte stammen unverändert aus dem Blindtest (Prüfsatz 2, Aufgabe H11,
Schreiber Claude Opus); gekürzt ist nur der Mittelteil.

<table>
<tr><th width="50%">Vorlage</th><th width="50%">Mit slopfrei überarbeitet</th></tr>
<tr><td valign="top">

**Mehr Sicherheit in der Werkstatt: Vier Neuerungen ab März**

Sicherheit ist keine Nebensache, sondern die Grundlage für unsere tägliche Arbeit. Damit wir alle gesund und
unversehrt nach Hause kommen, führen wir ab März vier Neuerungen ein. Sie betreffen jeden von uns, und wir zählen
auf Ihre Unterstützung.

Der Gehörschutz wird in der Maschinenhalle zur Pflicht. Der Lärmpegel an den Hobel- und Fräsmaschinen liegt über
dem empfohlenen Grenzwert. Gehörschutz steht am Eingang der Halle bereit. Wer lieber einen eigenen, angepassten
Gehörschutz verwenden möchte, kann diesen selbstverständlich benutzen.

[…]

Gemeinsam sorgen wir für einen sicheren Arbeitsplatz. Haben Sie weitere Ideen oder Anregungen? Sprechen Sie uns
jederzeit an, wir freuen uns auf Ihre Rückmeldungen.

</td><td valign="top">

**Vier Neuerungen in der Werkstatt ab März**

Damit wir alle gesund nach Hause kommen, führen wir ab März vier Neuerungen ein. Sie betreffen jede und jeden
von uns.

**Gehörschutz:** In der Maschinenhalle ist er ab März Pflicht, denn der Lärmpegel an den Hobel- und
Fräsmaschinen liegt über dem empfohlenen Grenzwert. Am Eingang der Halle liegt Gehörschutz bereit. Einen
eigenen, angepassten dürfen Sie ebenfalls benutzen.<br>
**Was Sie tun:** Tragen Sie in der Maschinenhalle Gehörschutz.

[…]

Haben Sie weitere Ideen oder Anregungen? Sprechen Sie uns jederzeit an.

</td></tr>
</table>

Gestrichen sind die Floskeln am Anfang und am Schluss, jede Neuerung hat ein Stichwort, und was die Leser tun
müssen, steht in einer eigenen Zeile. Alle Fakten sind geblieben. Die ganzen Texte:
[Vorlage](pruefung/eingaben/H11-arbeitssicherheit-schreinerei.md),
[Überarbeitung](pruefung/texte/pruefsatz2-opus-mit/H11.md). Die drei Beurteiler gaben der Überarbeitung im Mittel
8.0 von 10 Punkten. Claude Opus ohne Skill kam bei derselben Aufgabe auf 8.3; wie das einzuordnen ist, steht
unter [Nachweis](#nachweis).

## Das Modell in Kürze

Inghard Langer, Friedemann Schulz von Thun und Reinhard Tausch liessen ab etwa 1970 an der Universität Hamburg
Fachleute Texte unterschiedlicher Schwierigkeit auf gegensätzlichen Eigenschaftspaaren einschätzen. Eine Faktorenanalyse fasste die Merkmale zu vier
Dimensionen zusammen, den **Verständlichmachern**. Gemessen wird mit geschulten Beurteilern, die jede Dimension
unabhängig voneinander und blind auf einer Skala von `−−` bis `++` einstufen.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/modell-dunkel.png">
  <img src="assets/modell-hell.png" width="100%" alt="Die vier Verständlichmacher mit ihrem Ziel auf der Skala von minus-minus bis plus-plus: Einfachheit (geläufige Wörter, kurze Sätze, konkret, Fachwörter erklärt), Ziel plus bis plus-plus. Gliederung/Ordnung (roter Faden, Wichtiges zuerst, sichtbare Ordnung), Ziel plus bis plus-plus. Kürze/Prägnanz (nichts Überflüssiges, aber nicht gedrängt), Ziel null bis plus. Anregende Zusätze (Beispiele, Vergleiche, direkte Anrede), Ziel null bis plus.">
</picture>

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

**Kurz:** Der Skill hält sich nachweislich genauer an Ihr Material. Dass er Texte insgesamt besser macht, konnten
wir nicht zeigen: In zwei vorab festgelegten Prüfungen urteilten die Beurteiler über Texte mit Skill im Mittel
etwas schlechter als über Texte ohne Skill. Beides steht hier ungeschönt, wie es das Prüfprotokoll verlangt.

### Wie gemessen wurde

Die Methode folgt der Originalstudie des Hamburger Modells: Beurteiler stufen Texte auf den vier Skalen ein, ohne
zu wissen, wie sie entstanden sind. Anders als dort sind die Beurteiler **KI-Modelle, keine Menschen**.

- **Schreiber:** Claude Opus (das Standardmodell in Claude Code) und Claude Haiku (ein kleines Modell), je mit
  und ohne Skill. Ohne Skill bekamen sie denselben Auftrag wie ein Nutzer im Chat.
- **Aufgaben:** je sechs: zwei Blog- oder Ratgebertexte, ein Webtext, eine E-Mail oder Mitteilung, die
  Überarbeitung eines KI-Textes und die eines Amts- oder Rechtstextes.
- **Beurteiler:** drei unabhängige Claude-Sonnet-Agenten, also ein anderes Modell als die Schreiber. Sie
  beurteilten die 24 Texte jeder Runde blind, unter Zufallsnummern und in verschiedener Reihenfolge, nach
  [`pruefung/beurteilungsanleitung.md`](pruefung/beurteilungsanleitung.md). Bewertet wurden die vier
  Verständlichmacher, die Treue zum Material (0 bis 2), die KI-Anmutung (1 menschlich bis 5 KI) und ein
  Gesamturteil (1 bis 10).
- **Freigabekriterium, vor der Messung festgelegt**
  ([Entwurf, Abschnitt 7](docs/entwurf.md)): Mit Skill liegen
  alle Verständlichmacher im Optimalprofil, die Treue ist mindestens gleich, das Gesamturteil ist bei jedem
  Schreiber höher und in mindestens vier von sechs Aufgaben nicht tiefer, die KI-Anmutung ist tiefer, und die
  Kürze fällt nicht unter 0.
- **Trennung von Entwicklung und Prüfung:** Der Skill wurde an Entwicklungsaufgaben verbessert. Gemessen wurde an
  Prüfsätzen, die vorher eingefroren waren. Prüfsatz 2 schrieb ein eigener Agent; der Entwickler kannte ihn vor
  der Auswertung nicht. Texte, Schlüssel und Bewertungen liegen in [`pruefung/`](pruefung/), die Auswertung
  wiederholt `python3 pruefung/freigabe.py --schluessel … bewertung-*.json`.

### Ergebnisse der beiden Prüfsätze

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/nachweis-dunkel.png">
  <img src="assets/nachweis-hell.png" width="100%" alt="Punktdiagramm mit drei Feldern, Werte in der Tabelle darunter. Treue zum Material: mit Skill in allen vier Zeilen höher als ohne. Gesamturteil: mit Skill in allen vier Zeilen tiefer. KI-Anmutung: in Prüfsatz 1 etwa gleich, in Prüfsatz 2 mit Skill etwas tiefer, also menschlicher.">
</picture>

Mittelwerte aus je 18 Urteilen (6 Aufgaben × 3 Beurteiler), mit Skill gegen ohne Skill:

| | Opus mit | Opus ohne | Haiku mit | Haiku ohne |
|---|---|---|---|---|
| **Prüfsatz 1** · Treue (0–2) | **1.83** | 1.17 | **1.89** | 1.28 |
| Gesamturteil (1–10) | 7.89 | **8.17** | 7.17 | **7.78** |
| KI-Anmutung (1–5, tiefer ist besser) | 2.28 | 2.28 | 2.78 | 2.72 |
| **Prüfsatz 2** · Treue (0–2) | **1.78** | 1.50 | **1.56** | 1.44 |
| Gesamturteil (1–10) | 7.56 | **8.11** | 7.22 | **7.61** |
| KI-Anmutung (1–5, tiefer ist besser) | **2.56** | 2.61 | **2.72** | 3.00 |

Freigabe nach dem vorab festgelegten Kriterium: **nein** in beiden Prüfsätzen (3 und 4 von 5 Kriterien). Erfüllt
waren jeweils Optimalprofil, Treue und Kürze, in Prüfsatz 2 auch die tiefere KI-Anmutung. Verfehlt war beide Male
das Gesamturteil. Die drei Beurteiler lagen in 100 % der Fälle höchstens einen Punkt auseinander.

### Was die Zahlen bedeuten

- **Treue ist der belastbare Gewinn.** In beiden Prüfsätzen und bei beiden Schreibern erfanden Texte mit Skill
  weniger. Ohne Skill ergänzten die Modelle Menünamen, Hilfsangebote, Nutzenversprechen und Ratschläge, die nicht im
  Material standen; die Beurteiler vermerkten das in ihren Begründungen.
- **Ein besseres Gesamturteil gab es nicht.** Auch die Verbesserungen in den Entwicklungsrunden (bei Opus +0.16
  bis +0.33 Punkte) haben sich auf den ungesehenen Aufgaben nicht bestätigt.
- **Eine mögliche Erklärung** (nachträglich ermittelt, keine geprüfte Hypothese): Heutige Modelle schreiben schon
  ohne Skill im Optimalprofil des Hamburger Modells; ihr Abstand dazu lag fast immer bei 0. Viel Spielraum nach
  oben bleibt da nicht. Zudem hing das Gesamturteil der Beurteiler stark an Gliederung (r = 0.59) und KI-Anmutung
  (r = −0.49), kaum an der Treue (r = 0.15): Texte mit erfundenen Details bekamen im Mittel 7.58, treue Texte 7.79.
  Ein Text, der nur sagt, was im Material steht, wirkt neben einem ausgeschmückten nüchterner, und dieser Eindruck
  wog für die Beurteiler mehr als die erfundenen Stellen.
- **Was das für Sie heisst:** Der Skill lohnt sich, wo Genauigkeit zählt: Briefe an Kunden, Produkt- und
  Webtexte, Mitteilungen mit Fristen, Überarbeitungen von Amts- und Rechtstexten. Wer vor allem flüssige,
  ausgeschmückte Texte will und die Fakten ohnehin selbst prüft, gewinnt mit dem Skill wenig.

Der Modus **Beurteilen** wurde gesondert geprüft (Entwicklungsrunde 1, frühere Fassung des Skills): Bei 48
Einstufungen lag das Urteil des Skills 47-mal höchstens einen Punkt vom Mittel der drei Beurteiler entfernt,
im Mittel 0.31 Punkte.

### Grenzen der Messung

- KI beurteilt KI. Ob Menschen gleich urteilen, ist nicht geprüft; Beurteilungen durch Menschen sind willkommen
  (siehe Mitmachen).
- Sechs Aufgaben je Prüfsatz sind wenig. Dieselben Texte ohne Skill bekamen in verschiedenen Runden
  Gesamturteile, die bis etwa 0.3 Punkte auseinanderlagen.
- Prüfsatz 1 wurde nach seiner Auswertung zu Entwicklungsdaten; der Skill wurde danach weiter verändert. Die
  Fassungen sind als Git-Tags `pruefsatz-fassung` und `pruefsatz2-fassung` festgehalten, der Verlauf aller Runden
  steht im [Entwurf](docs/entwurf.md), Abschnitt 7.

## Und KI-Detektoren?

Trotz des Namens ist slopfrei kein «Humanizer». Er streicht Muster, die typisch für KI-Texte sind, weil sie die Verständlichkeit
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
assets/                     Grafiken der README; grafiken.py erzeugt sie aus den Bewertungsdaten
docs/                       Entwurf (entwurf.md) und Forschungsdossiers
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
Quellen zu Österreich, Hinweise aus den Normtexten und neue KI-Muster mit Beleg. Jede neue Regel braucht eine
Quelle und die Zuordnung zu einem Verständlichmacher, und jede Änderung am Skill einen Test. Wie das geht, steht in
[CONTRIBUTING.md](CONTRIBUTING.md); für Vorschläge gibt es [Vorlagen für Issues](https://github.com/arbnornika0/slopfrei/issues/new/choose).

Wer slopfrei in einer Arbeit zitiert, findet die Angaben in [CITATION.cff](CITATION.cff) oder über «Cite this
repository» oben rechts auf GitHub.

## Lizenz

MIT, siehe [LICENSE](LICENSE).

## English summary

*slopfrei* is an Agent Skill for German-language writing based on the Hamburg comprehensibility
model (Langer, Schulz von Thun & Tausch): simplicity, structure, concision and moderate stimulation, judged for a
specific readership. It writes, revises and reviews blog posts, web and product copy, emails, letters and
instructions in Swiss, German or Austrian spelling. The model is extended where research has criticised it:
an explicit reader analysis, concrete word, sentence and text rules from plain-language standards and reading
research, and a catalogue of patterns typical of German AI-generated text, each mapped to one of the four
dimensions. The evidence is documented: two frozen hold-out sets, blind ratings by independent AI raters, and every
source with its verification status. Result, reported as pre-registered: with the skill, texts stuck more closely
to the source material (fewer invented details) in both hold-out sets and for both writer models; the raters'
overall score, however, was slightly lower with the skill, so the pre-registered release criterion was not met. Install it in Claude Code with
`/plugin marketplace add arbnornika0/slopfrei`.
