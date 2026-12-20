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
  <a href="#wie-sieht-das-aus">Beispiel</a> ·
  <a href="#so-installieren-sie-slopfrei">Installation</a> ·
  <a href="#worauf-beruht-der-skill">Grundlage</a> ·
  <a href="#was-der-blindtest-zeigt">Nachweis</a> ·
  <a href="#english-summary">English</a>
</p>

**slopfrei** ist ein Skill für KI-Agenten wie Claude Code. Er schreibt, überarbeitet und beurteilt deutsche Texte
nach dem Hamburger Verständlichkeitsmodell. Dieses Modell aus der Psychologie der 1970er-Jahre macht
Verständlichkeit an vier Merkmalen fest, den Verständlichmachern: Einfachheit, Gliederung, Kürze und anregende
Zusätze.

Sprachmodelle schreiben flüssig, aber oft mit Floskeln und mit Details, die nirgends stehen. slopfrei hat dagegen
zwei Grundregeln: für bestimmte Leser schreiben und nichts erfinden.

## Wie sieht das aus?

Eine Mitteilung an die Mitarbeitenden einer Schreinerei: links der Entwurf eines Sprachmodells, rechts die
Überarbeitung von Claude Opus mit slopfrei. Beide Texte stammen unverändert aus dem Blindtest; gekürzt ist nur der
Mittelteil.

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

Die Floskeln fallen weg, und jede Neuerung bekommt ein Stichwort. Drei KI-Beurteiler gaben dieser Fassung 8,0 von
10 Punkten; die Fassung von Opus ohne Skill bekam 8,3. Ganze Texte:
[Vorlage](pruefung/eingaben/H11-arbeitssicherheit-schreinerei.md),
[Überarbeitung](pruefung/texte/pruefsatz2-opus-mit/H11.md).

## Was Sie bekommen

| Sie geben | Sie bekommen |
|---|---|
| Notizen und einen Auftrag | einen fertigen Text |
| einen Text, der verständlicher werden soll | eine Überarbeitung, die alle Fakten, Fristen und Zahlen der Vorlage übernimmt |
| einen Text mit der Frage «Wie verständlich ist das?» | je eine Stufe von `−−` bis `++` für die vier Verständlichmacher und die drei wirksamsten Verbesserungen |

Der Skill kennt sieben Textsorten: Blogartikel, Web- und Produkttexte, E-Mails, Briefe, Mitteilungen, Anleitungen
und Rechtstexte. Er schreibt nach Schweizer, deutscher oder österreichischer Rechtschreibung. Fehlt eine Angabe,
ohne die die Leser nicht handeln können, etwa eine Frist, setzt er `[offen: …]` ein, statt sie zu erfinden.

## So installieren Sie slopfrei

In Claude Code:

```
/plugin marketplace add arbnornika0/slopfrei
/plugin install slopfrei@slopfrei
```

Danach genügt eine Bitte auf Deutsch, etwa «Mach diesen Brief verständlicher».

- **Ohne Plugin:** `git clone https://github.com/arbnornika0/slopfrei ~/.claude/skills/slopfrei`
- **In claude.ai:** [`slopfrei.zip`](https://github.com/arbnornika0/slopfrei/releases/latest/download/slopfrei.zip)
  unter den Skills hochladen ([Anleitung](https://support.claude.com/en/articles/12512180-using-skills-in-claude));
  die Codeausführung muss eingeschaltet sein.
- **Andere Agenten:** Codex, Copilot, Cursor und Gemini CLI lesen laut ihren Dokumentationen das offene Format
  [Agent Skills](https://agentskills.io) ebenfalls.

## Worauf beruht der Skill?

Inghard Langer, Friedemann Schulz von Thun und Reinhard Tausch liessen ab etwa 1970 in Hamburg Texte von
Fachleuten einstufen. Daraus gewannen sie die vier Verständlichmacher. Beurteiler stufen jeden für sich ein, von
`−−` bis `++`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/modell-dunkel.png">
  <img src="assets/modell-hell.png" width="100%" alt="Die vier Verständlichmacher mit ihrem Ziel auf der Skala von minus-minus bis plus-plus: Einfachheit (geläufige Wörter, kurze Sätze, konkret, Fachwörter erklärt), Ziel plus bis plus-plus. Gliederung/Ordnung (roter Faden, Wichtiges zuerst, sichtbare Ordnung), Ziel plus bis plus-plus. Kürze/Prägnanz (nichts Überflüssiges, aber nicht gedrängt), Ziel null bis plus. Anregende Zusätze (Beispiele, Vergleiche, direkte Anrede), Ziel null bis plus.">
</picture>

Wer in ihren Studien die verbesserten Fassungen las, verstand und behielt deutlich mehr (Schulz von Thun 1975). Wo
das Modell Lücken hat, ergänzt slopfrei: eine Leseranalyse vor jedem Text, Regeln aus Normen für Einfache Sprache
und aus der Leseforschung und einen Katalog typischer Muster deutscher KI-Texte. Jede Regel nennt ihre Grundlage:
Studie, Norm, Leitfaden oder eigene Setzung. Mehr dazu in den [Grundlagen](docs/grundlagen.md) und in
[QUELLEN.md](QUELLEN.md).

## Was der Blindtest zeigt

Claude Opus und das kleinere Claude Haiku schrieben Texte zu zwei Prüfsätzen mit je sechs Aufgaben, jeweils mit und
ohne Skill. Ein Prüfsatz ist eine feste Aufgabenliste, an der der Skill vor der Messung nicht entwickelt wurde. Drei
KI-Beurteiler stuften die Texte ein, ohne zu wissen, welche mit Skill entstanden.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/nachweis-dunkel.png">
  <img src="assets/nachweis-hell.png" width="100%" alt="Punktdiagramm mit drei Feldern, Werte in der Tabelle darunter. Treue zum Material: mit Skill in allen vier Zeilen höher als ohne. Gesamturteil: mit Skill in allen vier Zeilen tiefer. KI-Anmutung: in Prüfsatz 1 etwa gleich, in Prüfsatz 2 mit Skill etwas tiefer, also menschlicher.">
</picture>

Mit Skill hielten sich die Texte genauer an das Material, vor allem Blog- und Webtexte, die aus Notizen
entstanden. Das Gesamturteil lag aber 0,3 bis 0,6 Punkte tiefer als ohne Skill. Vorab war festgelegt, dass es
höher liegen muss; der Skill hat diese Prüfung deshalb nicht bestanden. Methode, alle Zahlen und Grenzen:
[Nachweis](docs/nachweis.md).

## Und KI-Detektoren?

slopfrei streicht KI-Muster, weil sie Texte schwerer verständlich machen. Ob Detektoren Texte mit Skill seltener
als KI einstufen, haben wir nicht gemessen ([Nachweis](docs/nachweis.md#ki-detektoren)).

## Was der Skill nicht kann

- Er ersetzt keinen Test mit echten Lesern. Auch sein Nachweis beruht auf KI-Beurteilern.
- Er schreibt Einfache Sprache (kurze Sätze, geläufige Wörter) für ein breites Publikum, keine Leichte Sprache, wie
  sie Menschen mit Lernschwierigkeiten brauchen.
- Bei Rechtstexten soll die rechtliche Aussage gleich bleiben. Eine juristische Prüfung ersetzt er nicht.

## Mitmachen

Am meisten helfen Beurteilungen durch Menschen nach der [Beurteilungsanleitung](pruefung/beurteilungsanleitung.md).
Neue Regeln brauchen eine Quelle und einen Test; wie das geht, steht in [CONTRIBUTING.md](CONTRIBUTING.md).
Zitierangaben: [CITATION.cff](CITATION.cff).

Lizenz: [MIT](LICENSE).

## English summary

*slopfrei* is an Agent Skill that writes, revises and reviews German-language text based on the Hamburg
comprehensibility model (Langer, Schulz von Thun & Tausch). It writes for a defined readership and adds nothing
that is not in the source material. In two blind tests with a release criterion fixed beforehand, texts written
with the skill stuck more closely to the source material, but AI raters gave them an overall score 0.3 to 0.6
points lower (out of 10), so the skill did not pass. Details: [docs/nachweis.md](docs/nachweis.md).
