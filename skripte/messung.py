#!/usr/bin/env python3
"""Messbare Hinweise zur Verständlichkeit deutscher Texte.

Aufruf:
    python3 skripte/messung.py text.md
    python3 skripte/messung.py --json text.md
    cat text.md | python3 skripte/messung.py

Die Zahlen sind Hinweise, kein Urteil. Das Hamburger Verständlichkeitsmodell beruht auf der
Beurteilung durch Menschen, nicht auf Formeln. Lesbarkeitsformeln erfassen nur Oberflächen-
merkmale (Wort- und Satzlänge) und damit nur einen Teil der Dimension «Einfachheit» und
der Dimension «Kürze/Prägnanz». Gliederung/Ordnung und Anregende Zusätze misst keine Formel.

Nur Python-Standardbibliothek. Die Silbenzählung ist eine Näherung.
"""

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


def main(argumente):
    als_json = "--json" in argumente
    pfade = [a for a in argumente if a != "--json"]
    if pfade:
        with open(pfade[0], encoding="utf-8") as datei:
            text = datei.read()
    else:
        text = sys.stdin.read()
    m = messen(text)
    print(json.dumps(m, ensure_ascii=False, indent=2) if als_json else bericht(m))


if __name__ == "__main__":
    main(sys.argv[1:])
