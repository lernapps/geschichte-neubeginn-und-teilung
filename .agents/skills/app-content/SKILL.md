---
name: app-content
description: Use for any content work in this app - researching, writing, extending, correcting or reviewing its competencies, chapters, pages, rounds, questions, exercises, figures, terms or sources. This app's own content decisions; they take precedence over the generic lernapps content skills. Load it before you change any content.
---

# Content guide of this app

## Curriculum

Explainer „Neubeginn und Teilung 1945–1949“ des Epics Geschichte (lernapps/apps#546, Issue #524), Strang `geschichte/nachkriegszeit` der Lernlandkarte (https://lernapps.net/apps/map/geschichte.json). Deutschland, Geschichte, weiterführende Schule. Keine Klassenstufe in Titeln und Texten. Orientierung: Lehrpläne HE, BY, NW (willkommen, nicht verbindlich). Gemeinsame Regeln und Komponenten: Branch `vorgaben` (`konzepte/epic/regeln.md`, `konzepte/komponenten/`).

## Competencies

Kapitel `stunde-null` „Stunde Null?“: `recap` (kriegsende-1945, flucht-und-vertreibung) · `zonen` (potsdamer-konferenz: Ich kann erklären, was die Siegermächte 1945 auf der Potsdamer Konferenz beschlossen und wie Deutschland in Besatzungszonen geteilt wurde) · `entnazifizierung` (Ich kann erklären, was Entnazifizierung bedeutete und wie die Siegermächte sie umsetzten) · `alltag` (nachkriegsalltag, mit Urteil zur Leitfrage „Stunde Null?“).
Kapitel `zwei-staaten` „Zwei Staaten entstehen“: `recap` (weimarer-verfassung) · `kalter-krieg` (Ich kann erklären, wie nach 1945 der Kalte Krieg entstand) · `doppelte-staatsgruendung` (Ich kann erklären, wie es 1949 zur Gründung von zwei deutschen Staaten kam) · `grundgesetz` (Ich kann wichtige Grundsätze des Grundgesetzes nennen und Lehren aus Weimar zeigen; mit Urteil und Gegenwartsbezug). Übungs-IDs stehen in den Seiten (`zonen-*`, `entnazi-*`, `alltag-*`, `urteil-*`, `kk-*`, `staat-*`, `gg-*`).

## Content structure

Dateien: `src/<kapitel>/<seite>.yaml`, Seitenliste in `chapter.yaml`. Fest: Abschnitte `einstieg` (Leitfrage, Komponente), `erklaerung`, `quellen` (nur kalter-krieg), `uebung`, `urteil` (am Ende jedes Kapitels). Jede Seite 4–6 Übungen in verschiedenen Arten. Text möglichst unter 350 Wörtern, Verständlichkeit geht vor. Zweisprachig: jeder Text `{ de, en }`. Erste Seite jedes Kapitels (nach der Wiederholung) beginnt mit `ZeitstrahlAnzeige`. Die Familie Brandt (Frankfurt, Großvater Konrad, Lotte, Karl; Flüchtlinge Sommer) ist **erfunden** und als erfunden gekennzeichnet.
YAML-Falle: In Flow-Maps `{ de: …, en: … }` Texte mit Komma oder Doppelpunkt in Anführungszeichen setzen. `.vibe/sketches/quote-flow.py` tut das, setzt aber nur dort an, wo noch keine Anführungszeichen stehen; nach dem Lauf `npx vp check --fix`.

Am Ende jedes Kapitels (Abschnitt `urteil` der letzten Seite) steht eine `open-task` mit beiden Fragen: „Beschreibe in eigenen Worten, wie die Lage … war und was die Menschen dazu brachte, …“ und „Was hätte sich von außen ändern müssen, damit die Menschen anders gehandelt hätten?“, mit Musterantwort aus den Gründen des Kapitels.

## Language

Deutsch nach Wolf Schneider, Englisch plain English: kurze Sätze, starke Verben, konkrete Wörter. Verständlichkeit und Konsistenz gehen vor Kürze; ein Kind versteht den Text ohne Vorwissen. Zusammenhänge ausschreiben (weil, deshalb, trotzdem). Wo mehrere handeln, Lage und Motive jeder Seite zeigen. Ein Gedanke je Absatz. Vor Tabelle, Karte, Zeitstrahl und Schaubild ein Satz, welche Frage sie beantworten. Merksätze fassen nur zusammen, was vorher erklärt wurde. „Darstellung“ steht nur neben einer Quelle. Begriffe erklären, bevor eine Übung sie braucht. Wörtliche Zitate bleiben unverändert; Auslassungen mit […] zeigen.

## Terminology

Feste Begriffe beider Kapitel: „Siegermächte“ (victorious powers, nicht „Sieger“, „Mächte“, „Besatzungsmächte“); „Westmächte“ = USA, Großbritannien, Frankreich; „westliche Zonen“ (nicht „Westzonen“); „sowjetische Zone“; „Sowjetunion“; „neues Geld“ / „D-Mark“ (new money); „Staaten“ für Deutschland, Polen, Bundesrepublik, DDR; „Länder“ (EN „Länder“) nur für die Teilgebiete innerhalb der Zonen und der Bundesrepublik.

Du-Form. Begriffe: Besatzungszone, Potsdamer Abkommen, Entnazifizierung, Spruchkammer, Persilschein, Schwarzmarkt, Kalter Krieg, Marshallplan, Luftbrücke, Parlamentarischer Rat, Grundgesetz, Konstruktives Misstrauensvotum (je einmal als `definition`). Täterbegriffe wie „Mitläufer“ in Anführungszeichen oder erklärt. In `ordering` keine Zahl in den Optionen; Zahlen stehen in der Erklärung.

## Exercise patterns

Quelle einordnen: `single-choice` mit `quote` als Material (`kalter-krieg`, `kk-absicht`). Ordnen: `ordering` ohne Zahlen (`zonen-reihenfolge`, `staat-reihenfolge`). Zuordnen: `matching` (`zonen-staedte`, `gg-lehren`). Belege und Perspektiven: `multiple-choice` (`urteil-belege`, `kk-ostsicht`). Zahl: `number` (`staat-blockade`). Urteil: Belege per `multiple-choice`, Urteilsart per `single-choice`, dieselbe Leitfrage am Anfang und Ende. Richtige Option nie länger als die falschen; falsche Optionen sind typische Fehlvorstellungen.

## Figures

Komponenten aus `vorgaben` (Herkunft im Dateikopf): `KarteAnzeige` (G-02) mit Daten `deutschland-grundkarte`, `zonen-gebiete`, `zonen-orte` (Gebiete per `.vibe/sketches/zonen.py` aus Näherungen erzeugt, vereinfacht), `SchaubildAnzeige` (G-03) mit `verfassung-weimar-*` (Herkunft geschichte-weimarer-republik) und `verfassung-gg-*` (eigen), `ZeitstrahlAnzeige` (G-01). Fotos in `src/images/` mit Nachweis aus `bilder/geschichte-neubeginn-und-teilung/nachweis.yaml`; fehlende Originale (Fragebogen, DDR-Gründung, Grundgesetz-Unterzeichnung) werden beschrieben und verlinkt.

Eine Zeile je Komponente (Name · eingeführt auf · Bedienung · Begriffe · Beschriftungen). Nur die Einführungsseite erklärt die Komponente, spätere Seiten nennen die Aufgabe.

- `ZeitstrahlAnzeige` · `stunde-null/zonen` · keine Bedienung · „Zeitleiste“, „Ausschnitt“ · „Maßstab: große Zeitleiste“, Abschnitt „Neubeginn und Teilung“, „Eingetragen:“, „Davor schon eingetragen:“ (nur „Kriegsende“).
- `KarteAnzeige` · `stunde-null/zonen` · Knöpfe über der Karte schalten den Zeitpunkt um (Pfeiltasten) · „Gebiet“, „Zone“, „neu“ · „Gebiete:“, „Orte:“, `neuLegende` = „neu“; kurze Namen in der Karte („Östlich von Oder und Neiße“, „Bundesrepublik“, „DDR“, Kürzel „BR“, nicht „BRD“).
- `SchaubildAnzeige` · `zwei-staaten/grundgesetz` · keine Bedienung, schmal ohne Pfeile · „Schaubild“, „Kasten“ · „Schaubild 1/2: …“, „Die Pfeile als Sätze:“, „Volk“, „Amt“, „Versammlung“, „Staatsoberhaupt“; Artikelnummer im Satz unter dem Bild; Kastentexte kurz, sonst laufen sie über.

## Sources

Lernlandkarte Geschichte; Fachliteratur zu Potsdamer Abkommen, Entnazifizierung, Truman-Doktrin, Marshallplan, Währungsreform, Berlin-Blockade, Grundgesetz. Wörtliche Zitate nur kurz und amtlich (Truman 12.3.1947, Marshall 5.6.1947, Grundgesetz Art. 1); Potsdam und Fragebogen als Nacherzählung bzw. Nachbildung gekennzeichnet. Zahlen mit Spanne (Flüchtlinge 12–14 Millionen, Kalorien 1.000–1.500). Ungeprüft: Internetzugang war eingeschränkt, Fakten aus Fachwissen.

## Adding a chapter or round

1. Kompetenzen des Kapitels in der Lernlandkarte lesen. 2. Ordner `src/<kapitel>/` mit `chapter.yaml` und Seiten, ins `chapters` von `src/app.yaml`. 3. Nach dem Muster einer vorhandenen Seite schreiben (Zeitstrahl, Leitfrage, Quelle mit Kärtchen, 4–5 Übungen, Urteil). 4. Bilder über die Bilder-Session besorgen. 5. `quote-flow.py` und `npx vp check --fix`, `npx vp build`, `npx --no -- lernapps check`. 6. Inhalt dieses Leitfadens nachführen und committen.

## Rules learned from mistakes

- Flow-Maps `{ de: …, en: … }`: Texte mit Komma oder Doppelpunkt in Anführungszeichen. Ein Text, der mit `{` beginnt (`{von} {verb}`), nie durch ein Skript quoten lassen; `texte` von `SchaubildAnzeige` von Hand prüfen.
- Ein Skript, das Anführungszeichen setzt, darf nie ein zweites Mal über dieselbe Datei laufen, ohne vorher zu prüfen, dass keine Werte mit eingebetteten Anführungszeichen entstehen (`grep "'\""`).
- Jede Übung ohne den Seitentext lösbar? Dann umbauen (Regel Nachtrag 3 des Epics).
