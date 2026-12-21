#!/usr/bin/env python3
"""Messbare Hinweise zur Verständlichkeit deutscher Texte.

Aufruf:
    python3 skripte/messung.py text.md
    python3 skripte/messung.py --json text.md
    cat text.md | python3 skripte/messung.py
    python3 skripte/messung.py text.md --vorlage vorlage.md

Mit --vorlage vergleicht das Skript eine Überarbeitung mit ihrer Vorlage: Es meldet Zahlen,
Quellenangaben in Klammern, «»-Zitate und Überschriften, die fehlen oder neu sind, die Sätze
der Vorlage, die wörtlich stehen geblieben sind, und Formeln, die sich wiederholen. Jede Meldung
ist eine Stelle zum Nachsehen, kein Fehlerbeweis.

Die Zahlen sind Hinweise, kein Urteil. Das Hamburger Verständlichkeitsmodell beruht auf der
Beurteilung durch Menschen, nicht auf Formeln. Lesbarkeitsformeln erfassen nur Oberflächen-
merkmale (Wort- und Satzlänge) und damit nur einen Teil der Dimension «Einfachheit» und
der Dimension «Kürze/Prägnanz». Gliederung/Ordnung und Anregende Zusätze misst keine Formel.

Nur Python-Standardbibliothek. Die Silbenzählung ist eine Näherung.
"""

import collections
import json
import re
import statistics
import sys

VOKALE = set("aeiouäöüyAEIOUÄÖÜY")
# Vokalverbindungen, die als ein Silbenkern zählen
DIPHTHONGE = ("ai", "au", "äu", "eu", "ei", "ey", "ay", "ie", "aa", "ee", "oo")

# Abkürzungen, nach deren Punkt kein Satz endet (kleingeschrieben, ohne Punkt)
ABKUERZUNGEN = {
    "z", "b", "u", "a", "d", "h", "o", "s", "v", "vgl", "bzw", "ca", "usw", "etc", "nr",
    "dr", "prof", "evtl", "ggf", "inkl", "exkl", "max", "min", "bzgl", "zb", "st", "abs",
    "art", "ziff", "lit", "mio", "mrd", "fr", "chf", "tel", "jh", "jhd", "hr", "fr",
}

NOMINAL_ENDUNGEN = (
    "ung", "ungen", "heit", "heiten", "keit", "keiten", "ion", "ionen", "ität", "itäten",
)

MARKDOWN_ZEICHEN = re.compile(r"(\*\*|__|\*|_|`|^#{1,6}\s*|^>\s?)", re.MULTILINE)
LISTENPUNKT = re.compile(r"^\s*(?:[-*•+]|\d+[.)])\s+")
TITEL = re.compile(r"^\s*#{1,6}\s+")
WORT = re.compile(r"[A-Za-zÄÖÜäöüßÀ-ÿ]+(?:[-'’][A-Za-zÄÖÜäöüßÀ-ÿ]+)*")


def silben(wort):
    """Zählt die Silben eines deutschen Wortes näherungsweise über Silbenkerne."""
    w = wort.lower().replace("qu", "qv")  # «qu»: das u ist kein Silbenkern
    anzahl = 0
    i = 0
    while i < len(w):
        if w[i] in VOKALE:
            anzahl += 1
            if w[i:i + 2] in DIPHTHONGE:
                i += 2
            else:
                i += 1
            # weitere Vokale direkt danach bilden eigene Kerne (z. B. «neue» = neu-e)
        else:
            i += 1
    return max(anzahl, 1)


def _ohne_markdown(zeile):
    zeile = LISTENPUNKT.sub("", zeile)
    return MARKDOWN_ZEICHEN.sub("", zeile).strip()


def _saetze_einer_zeile(zeile):
    """Trennt eine Textzeile an Satzzeichen, ohne an Abkürzungen zu trennen."""
    teile = []
    anfang = 0
    for treffer in re.finditer(r"[.!?]+(?=\s|$)", zeile):
        ende = treffer.end()
        if treffer.group().startswith("."):
            vorher = re.search(r"([A-Za-zÄÖÜäöü]+)\.*$", zeile[anfang:treffer.start() + 1])
            if vorher and vorher.group(1).lower() in ABKUERZUNGEN:
                continue
            # Ordnungszahl mitten im Satz («14. Oktober», «3. Säule»): ein- oder zweistellige
            # Zahl mit Punkt, danach geht der Text weiter
            if re.search(r"(?<!\d)\d{1,2}\.$", zeile[:treffer.start() + 1]) and re.match(r"\s+\S", zeile[ende:]):
                continue
        satz = zeile[anfang:ende].strip()
        if satz:
            teile.append(satz)
        anfang = ende
    rest = zeile[anfang:].strip()
    if rest:
        teile.append(rest)
    return teile


def saetze(text):
    """Zerlegt den Text in Satzeinheiten. Titel und Listenpunkte zählen je als Einheit."""
    einheiten = []
    absatz = []

    def absatz_abschliessen():
        if absatz:
            einheiten.extend(_saetze_einer_zeile(" ".join(absatz)))
            absatz.clear()

    for roh in text.splitlines():
        if not roh.strip():
            absatz_abschliessen()
            continue
        if TITEL.match(roh) or LISTENPUNKT.match(roh):
            absatz_abschliessen()
            zeile = _ohne_markdown(roh)
            if zeile:
                einheiten.extend(_saetze_einer_zeile(zeile))
            continue
        absatz.append(_ohne_markdown(roh))
    absatz_abschliessen()
    return [e for e in einheiten if woerter(e)]


def woerter(text):
    """Alle Wörter: Token mit Buchstaben. Reine Zahlen zählen nicht."""
    return WORT.findall(text)


def _buchstaben(wort):
    return sum(1 for z in wort if z.isalpha())


def messen(text):
    einheiten = saetze(text)
    alle_woerter = woerter(" ".join(einheiten))
    n_woerter = len(alle_woerter)
    n_saetze = len(einheiten)
    silben_je_wort = [silben(w) for w in alle_woerter]
    n_silben = sum(silben_je_wort)
    laengen = [len(woerter(s)) for s in einheiten]

    ergebnis = {
        "woerter": n_woerter,
        "saetze": n_saetze,
        "silben": n_silben,
        "satzlaenge_mittel": None,
        "satzlaenge_median": None,
        "satzlaenge_sd": None,
        "satzlaenge_max": max(laengen) if laengen else 0,
        "anteil_saetze_ueber_20": None,
        "anteil_saetze_ueber_25": None,
        "anteil_saetze_ueber_30": None,
        "anteil_lange_woerter": None,
        "wstf1": None,
        "wstf4": None,
        "flesch_amstad": None,
        "lix": None,
        "nominalstil_je_100": None,
        "gedankenstriche": len(re.findall(r"\s[–—]\s|—", text)),
        "listenpunkte": sum(1 for z in text.splitlines() if LISTENPUNKT.match(z)),
        "titel": sum(1 for z in text.splitlines() if TITEL.match(z)),
        "fettungen": len(re.findall(r"\*\*[^*]+\*\*|__[^_]+__", text)),
    }
    if not n_woerter or not n_saetze:
        return ergebnis

    sl = n_woerter / n_saetze
    asw = n_silben / n_woerter
    ms = 100 * sum(1 for s in silben_je_wort if s >= 3) / n_woerter
    es = 100 * sum(1 for s in silben_je_wort if s == 1) / n_woerter
    iw = 100 * sum(1 for w in alle_woerter if _buchstaben(w) > 6) / n_woerter

    ergebnis.update({
        "satzlaenge_mittel": sl,
        "satzlaenge_median": statistics.median(laengen),
        "satzlaenge_sd": statistics.pstdev(laengen),
        "anteil_saetze_ueber_20": 100 * sum(1 for l in laengen if l > 20) / n_saetze,
        "anteil_saetze_ueber_25": 100 * sum(1 for l in laengen if l > 25) / n_saetze,
        "anteil_saetze_ueber_30": 100 * sum(1 for l in laengen if l > 30) / n_saetze,
        "anteil_lange_woerter": iw,
        # 1. Wiener Sachtextformel (Bamberger & Vanecek 1984), für Sachtexte
        "wstf1": 0.1935 * ms + 0.1672 * sl + 0.1297 * iw - 0.0327 * es - 0.875,
        # 4. Wiener Sachtextformel als Gegenprobe (nur MS und SL)
        "wstf4": 0.2744 * ms + 0.2656 * sl - 1.693,
        # Flesch-Reading-Ease, deutsche Anpassung nach Amstad (1978)
        "flesch_amstad": 180 - sl - 58.5 * asw,
        # Lesbarkeitsindex LIX (Björnsson 1968)
        "lix": sl + iw,
        "nominalstil_je_100": 100 * sum(
            1 for w in alle_woerter if w[0].isupper() and w.lower().endswith(NOMINAL_ENDUNGEN)
        ) / n_woerter,
    })
    return ergebnis


def _zahl(wert, stellen=1):
    return "–" if wert is None else f"{wert:.{stellen}f}"


def bericht(m):
    zeilen = [
        "Messbare Hinweise (kein Urteil: Gliederung und Anregende Zusätze misst keine Formel)",
        "",
        f"Wörter: {m['woerter']}   Satzeinheiten: {m['saetze']}",
        "",
        "Einfachheit (Hinweise)",
        f"  Satzlänge: Mittel {_zahl(m['satzlaenge_mittel'])}, Median {_zahl(m['satzlaenge_median'])}, "
        f"längster Satz {m['satzlaenge_max']} Wörter",
        f"  Sätze über 20 Wörter: {_zahl(m['anteil_saetze_ueber_20'], 0)} %, "
        f"über 25: {_zahl(m['anteil_saetze_ueber_25'], 0)} %, über 30: {_zahl(m['anteil_saetze_ueber_30'], 0)} %",
        f"  Wörter mit mehr als 6 Buchstaben: {_zahl(m['anteil_lange_woerter'], 0)} %",
        f"  Nominalstil (-ung, -heit, -keit, -ion, -ität je 100 Wörter): {_zahl(m['nominalstil_je_100'])}",
        f"  Wiener Sachtextformel 1: {_zahl(m['wstf1'])}, Gegenprobe Formel 4: {_zahl(m['wstf4'])}"
        "  (Schulstufe; 4 = sehr leicht, 15 = sehr schwer)",
        f"  Flesch nach Amstad: {_zahl(m['flesch_amstad'], 0)}  (höher = leichter; Zeitungen etwa 50 bis 60)",
        f"  LIX: {_zahl(m['lix'], 0)}  (höher = schwerer; Skalen uneinheitlich, über 60 gilt als schwer)",
        "  Die Silbenzählung ist eine Näherung (Fremdwörter, Fugen wie «Museum»).",
        "",
        "Rhythmus",
        f"  Streuung der Satzlänge (Standardabweichung): {_zahl(m['satzlaenge_sd'])} Wörter",
        "",
        "Äussere Form",
        f"  Titel: {m['titel']}   Listenpunkte: {m['listenpunkte']}   Fettungen: {m['fettungen']}   "
        f"Gedankenstriche: {m['gedankenstriche']}",
    ]
    return "\n".join(zeilen)


# --- Vergleich mit der Vorlage -------------------------------------------------------------

QUELLE = re.compile(r"\((?:[^()]|\([^()]*\))*?\b(?:1[89]|20)\d\d[a-z]?\b(?:[^()]|\([^()]*\))*\)")
ZAHL = re.compile(r"(?<![\w.])\d+(?:[’'.,]\d+)*(?:\s?%)?")
ZITAT = re.compile(r"«([^»]{3,})»|\"([^\"]{3,})\"|„([^“]{3,})“")
UEBERGANG = re.compile(
    r"\b(zudem|zusätzlich|ausserdem|außerdem|darüber hinaus|insgesamt|letztlich|grundsätzlich)\b", re.I)


def _ohne_quellen(text):
    return QUELLE.sub(" ", text)


def _fliesstext(text):
    """Text ohne Tabellen und Titel; Listenzeichen und Nummern am Zeilenanfang entfernt."""
    return "\n".join(LISTENPUNKT.sub("", z) for z in text.splitlines()
                     if z.strip() and not z.lstrip().startswith("|") and not TITEL.match(z))


def _titel(text):
    return [MARKDOWN_ZEICHEN.sub("", z).strip() for z in text.splitlines() if TITEL.match(z)]


def _norm(satz):
    return re.sub(r"\s+", " ", MARKDOWN_ZEICHEN.sub("", satz)).strip()


def _satzanfaenge(text):
    """Die ersten drei Wörter jedes Satzes, kleingeschrieben."""
    anfaenge = []
    for satz in saetze(_fliesstext(text)):
        w = WORT.findall(satz)
        if len(w) >= 4:
            anfaenge.append(" ".join(w[:3]).lower())
    return collections.Counter(anfaenge)


def vergleichen(fassung, vorlage):
    """Abgleich Überarbeitung gegen Vorlage. Gibt ein Wörterbuch mit Funden zurück."""
    def zaehlen(muster, text):
        return collections.Counter(m.group(0).strip() for m in muster.finditer(text))

    qv, qf = zaehlen(QUELLE, vorlage), zaehlen(QUELLE, fassung)
    zv = collections.Counter(z.strip() for z in ZAHL.findall(_ohne_quellen(_fliesstext(vorlage))))
    zf = collections.Counter(z.strip() for z in ZAHL.findall(_ohne_quellen(_fliesstext(fassung))))
    zitate_v = {next(g for g in m.groups() if g) for m in ZITAT.finditer(vorlage)}
    fassung_flach = re.sub(r"\s+", " ", fassung)
    saetze_v = [_norm(x) for x in saetze(_fliesstext(vorlage)) if len(WORT.findall(x)) >= 6]
    saetze_f = {_norm(x) for x in saetze(_fliesstext(fassung))}
    gleich = [x for x in saetze_v if x in saetze_f]
    anfaenge = _satzanfaenge(fassung)
    return {
        "quellen_fehlen": sorted((qv - qf).elements()),
        "quellen_neu": sorted((qf - qv).elements()),
        "zahlen_fehlen": sorted((zv - zf).elements()),
        "zahlen_neu": sorted((zf - zv).elements()),
        "zitate_veraendert": sorted(z for z in zitate_v if re.sub(r"\s+", " ", z) not in fassung_flach),
        "titel_vorlage": _titel(vorlage),
        "titel_fassung": _titel(fassung),
        "saetze_vorlage": len(saetze_v),
        "saetze_unveraendert": len(gleich),
        "fuelluebergaenge": dict(collections.Counter(m.group(0).lower() for m in UEBERGANG.finditer(fassung))),
        "wiederkehrende_anfaenge": {a: n for a, n in anfaenge.most_common(8) if n >= 3},
    }


def vergleich_bericht(v):
    z = ["", "Abgleich mit der Vorlage (jede Meldung ist eine Stelle zum Nachsehen)"]
    def zeile(titel, fehlt, neu):
        if fehlt or neu:
            z.append(f"  {titel}: fehlt {fehlt or '–'} | neu {neu or '–'}")
    zeile("Quellenangaben", v["quellen_fehlen"], v["quellen_neu"])
    zeile("Zahlen", v["zahlen_fehlen"], v["zahlen_neu"])
    if v["zitate_veraendert"]:
        z.append(f"  Zitate nicht mehr wörtlich vorhanden: {v['zitate_veraendert']}")
    titel_fehlen = [t for t in v["titel_vorlage"] if t not in v["titel_fassung"]]
    titel_neu = [t for t in v["titel_fassung"] if t not in v["titel_vorlage"]]
    if titel_fehlen:
        z.append(f"  Überschriften der Vorlage fehlen oder sind verändert: {titel_fehlen}")
    if titel_neu:
        z.append(f"  Neue Überschriften: {titel_neu}")
    if len(z) == 2:
        z.append("  Treue: keine Abweichung bei Quellen, Zahlen, Zitaten und Überschriften")
    if v["saetze_vorlage"]:
        anteil = 100 * v["saetze_unveraendert"] / v["saetze_vorlage"]
        z.append(f"  Sätze der Vorlage wörtlich übernommen: {v['saetze_unveraendert']} von "
                 f"{v['saetze_vorlage']} ({anteil:.0f} %). Jeder übernommene Satz braucht eine leere "
                 "Zeile in der Fundliste.")
    if v["fuelluebergaenge"]:
        z.append(f"  Füllübergänge in der Fassung: {v['fuelluebergaenge']}")
    if v["wiederkehrende_anfaenge"]:
        z.append(f"  Wiederkehrende Satzanfänge (3 und mehr): {v['wiederkehrende_anfaenge']}")
    return "\n".join(z)


def main(argumente):
    als_json = "--json" in argumente
    argumente = [a for a in argumente if a != "--json"]
    vorlage = None
    if "--vorlage" in argumente:
        i = argumente.index("--vorlage")
        with open(argumente[i + 1], encoding="utf-8") as datei:
            vorlage = datei.read()
        argumente = argumente[:i] + argumente[i + 2:]
    if argumente:
        with open(argumente[0], encoding="utf-8") as datei:
            text = datei.read()
    else:
        text = sys.stdin.read()
    m = messen(text)
    v = vergleichen(text, vorlage) if vorlage is not None else None
    if als_json:
        print(json.dumps({**m, "vergleich": v} if v else m, ensure_ascii=False, indent=2))
    else:
        print(bericht(m) + (vergleich_bericht(v) if v else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
