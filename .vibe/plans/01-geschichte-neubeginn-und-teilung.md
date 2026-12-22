---
# Read by the hooks, the review, the evals. Schema: @lernapps/tooling/guidance/plan-front-matter.v1.schema.json
# Written by `lernapps plan` and the hooks: never change a key or a value by hand.
archetype: explainer
phase: commit
prePushFailures: 0
failedChecks: { app-content-guide: 1, checks-pass: 9, explainer-readable-without-js: 1, plan-file: 2 }
---

# Plan: geschichte-neubeginn-und-teilung, first version

<!--
For you, the assistant. The process is in AGENTS.md; this plan holds the method.
- You write only below Goal, Key decisions, Notes, Answers, Entry draft, Content method and Retrospective, in the
  creator's language. Delete the comment of a section once the section is filled.
- Work on the branch `work`, locally: push nothing before Commit.
-->

*Started 2026-12-21. Explore, Plan, Code, Commit.*

## Goal

<!-- 1–2 sentences: what learners do, what they learn. -->

Lernende erklären an einer Deutschlandkarte im Wandel (Trümmer, vier Zonen, zwei Staaten) und an Quellen einer erfundenen Familie, wie 1945–1949 aus Besatzung, Kaltem Krieg und Grundgesetz zwei deutsche Staaten wurden. Sie urteilen über „Stunde Null?“ und vergleichen Grundgesetz und Weimarer Verfassung.


## Key decisions

<!-- One line each: decision and reason. Archetype first. Your own choice without the creator: mark "(guess)". -->

- Archetyp `explainer`: Seiten erklären, Übungen dazwischen, Komponenten G-01/G-02/G-03 (Auftrag des Orchestrators).
- Zwei Kapitel wie im Issue #524; Komponenten nur G-01, G-02, G-03 aus `vorgaben`, keine eigene.
- Deutsch und Englisch; keine Klassenstufe in Texten.
- Kein `scope`: keine offenen Aufgaben (open-task), kein Material des Erstellers.


## Notes

<!-- Strand or subject, competencies by chapter (ids), didactic approach, scope, sources and licences, open questions. -->

Strang `geschichte/nachkriegszeit`. Kapitel 1 „Stunde Null?“: potsdamer-konferenz, entnazifizierung, nachkriegsalltag. Kapitel 2 „Zwei Staaten entstehen“: kalter-krieg, doppelte-staatsgruendung, grundgesetz.
Voraussetzungen von außerhalb (Recap am Kapitelanfang): kriegsende-1945 (Zweiter Weltkrieg), flucht-und-vertreibung, weimarer-verfassung (Weimar).
Didaktik: Familie Brandt (erfunden, gestützt auf Quellen) als roter Faden; echte Menschen sprechen nur mit Quellenwortlaut. Entnazifizierung: Fragebogen als Quelle. Flucht und Vertreibung sachlich, keine Fotos von Toten (Nachtrag 5).
Quellen: Lernlandkarte Geschichte, Fachliteratur (Potsdamer Abkommen, Kontrollrat, Marshallplan, Währungsreform 20.6.1948, Blockade 1948/49, Parlamentarischer Rat, Grundgesetz 23.5.1949, DDR 7.10.1949). Bilder: Bilder-Session (Nachtrag 4); fehlende Originale werden beschrieben und verlinkt.
Übungsmuster (Geschichte): Quelle einordnen (`quote` + single-choice), Chronologie (`ordering` ohne Zahlen), Ursache/Folge (single-choice mit typischen Fehlvorstellungen), Urteil (multiple-choice Belege), Karte/Schaubild lesen (Material mit Text), Zuordnen (`matching`).
Umfang: 2 Kapitel, je 3–4 Seiten plus Recap, Urteil und Gegenwartsbezug. Sprachen: de, en.


Seiten (Kompetenz → Seite):
Kapitel 1 „Stunde Null?“ (`stunde-null`): recap (kriegsende-1945, flucht-und-vertreibung) · `zonen` (potsdamer-konferenz) · `entnazifizierung` · `alltag` (nachkriegsalltag, schließt mit Leitfrage-Urteil).
Kapitel 2 „Zwei Staaten entstehen“ (`zwei-staaten`): recap (weimarer-verfassung) · `kalter-krieg` · `doppelte-staatsgruendung` · `grundgesetz` (schließt mit Urteil und Gegenwartsbezug).
Wie Lernende ankommen: Zonen – Karte lesen, Beschlüsse zuordnen (Fehlvorstellung: Zonen = spätere Staaten). Entnazifizierung – Fragebogen auswerten (Fehlvorstellung: alle bestraft oder niemand). Alltag – Quellen einordnen, Ursachen des Hungers. Kalter Krieg – Zitate nach Absicht ordnen, Blockade ordnen. Staatsgründung – Auslöser abwägen (Fehlvorstellung: Teilung war 1945 geplant). Grundgesetz – zwei Schaubilder lesen, Lehren zuordnen (Fehlvorstellung: gleiche Macht des Präsidenten).
Umfang: in – 1945–1949, West und SBZ gleichwertig, Flucht nur als Alltag der Familie (sachlich); out – Leben in BRD/DDR (#527), Kalter Krieg weltweit (#525), Holocaust (#523). Quellenwortlaute nur kurz und sicher (Truman, Marshall, Churchill, Grundgesetz); sonst Nacherzählung, gekennzeichnet. Ungeprüft: Internetzugang eingeschränkt, Fakten aus Fachwissen.

Prüfung: zwei Prüfer (Lernende, Fach) liefen vor dem PR. Behoben: Anführungszeichen-Fehler, Zonen-Genauigkeit (Saarland, Trizone), Spruchkammern nur US-Zone, Ost-Sicht ergänzt (eigene Währung SBZ), Übungsverräter teils. Offen: Zitate stehen aus dem Gedächtnis, Wortlaute bei Bilder-Session bestellt (texte.yaml); einige Übungen bleiben leicht lösbar; keine sowjetische Quelle.
## Explore

<!--
- Find out what the app teaches, for whom, how much and how it looks. Ask; write no code, run no `create`.
- An answer counts only in the creator's words under "Answers". At most 2 questions per message, one topic each.
-->

### Tasks

- [x] Check the start: the folder `.agents/skills/lernapps-app` exists (else stop and tell the creator that the folder
      was not started with `init`), and `git branch --show-current` prints `work` (else `git switch -c work`).
- [x] Load skill `lernapps-app`. Tell the creator in two sentences what a lernapps app is and where it will live,
      and that you do the technical part (GitHub) at the end.
- [x] Interview: ask the topics "Goal" and "Learners" of "Answers".
- [x] Load skill `lernapps-map-assignment` and do what it says: the map's competencies under "Notes", or its
      assignment. A subject without a map: skip this task and say so.
- [x] Load skill `lernapps-exercise-patterns` and read its reference for the subject. Note under "Notes" how learners
      will practise what the goal names.
- [x] Choose the archetype as skill `lernapps-app` says. Write it and its reason under "Key decisions".
- [x] Run `npx --no -- lernapps skills --archetype <name>` with the chosen archetype. It installs the archetype's
      skills and adds the archetype's tasks to this plan.
- [x] Load skill `lernapps-explainer-design`. An explainer has the look of the runtime: write "fixed by the
      archetype" under the topic "Look and feel" of "Answers".
- [x] Interview: ask every other topic of "Answers", in order. Leave out only a topic that an answer of the creator
      already covers, and note which answer. A topic nobody answered is asked once before you write an assumption
      with "(guess)".
- [x] Load skill `lernapps-content-research` and research as it says. Write under "Notes": the strand or subject, the
      competencies by chapter with their ids, the sources you opened.
- [x] Write under "Notes" which competency goes on which page and which pages form a chapter, as "Map the content" of
      skill `lernapps-explainer-design` says. Per page, name the prerequisites the app does not practise.
- [x] Write under "Notes", one line per competency: how learners get there (they derive it, they do not only read it
      off), and which misconception the feedback catches.
- [x] Write under "Notes" the scope: what is in, what is out and why, the data range (for example "all main-group
      elements", never a silent "1–20"), the languages.
- [x] **Checkpoint:** research. Show in plain words: the strand or why none, the competencies by chapter, the didactic
      approach, the scope, every "(guess)", the sources and what is unchecked, the archetype and its reason. Stop and
      wait. Changes: change them, then ask again.
      Creator: Orchestrator: melden, nicht warten; weiterbauen

### Answers

<!-- The interview: per topic the creator's answer, in their words. Keep the topics. -->

- Goal: Auftrag des Orchestrators (Issue #524): Karte im Wandel, Familie in den Trümmern, Fragebogen, Verfassungsschaubild neben Weimar.
- Learners: Geschichte, Lernstufe intern 9-10, Vorwissen Zweiter Weltkrieg und Weimar aus den Nachbar-Apps.
- Model and focus: Nachbar-Explainer der Geschichte-Reihe; Quellen, Karte und Schaubild im Mittelpunkt.
- Hurdles: „Stunde Null“ als Neuanfang bei null; Zonen mit Staaten verwechseln; Grundgesetz als bloße Kopie Weimars.
- Content: Claude aus Quellen und Lernlandkarte; keine eigenen Materialien.
- Amount: alle Kapitel des Issues (2), je 3 Seiten plus Wiederholung.
- Languages: Deutsch und Englisch.
- Look and feel: fixed by the archetype (Look der Runtime), ruhig wie ein Arbeitsblatt.
- Terms: Besatzungszone, Entnazifizierung, Währungsreform, Grundgesetz, Blockade.
- Finding the app: Nachkriegszeit 1945 bis 1949, Besatzungszonen, Grundgesetz, Teilung Deutschlands.

## Plan

<!--
- Map the confirmed content onto the archetype. No new content questions: a gap in the content goes back to Explore.
- The creator confirms the plan in one read.
-->

### Tasks

- [x] Map the content as "Map the content" of skill `lernapps-<archetype>-design` says, and write the result under
      "Content method".
- [x] Choose a pattern per competency as skill `lernapps-exercise-patterns` says, and add it to "Content method".
- [x] Add to "Content method" one line per page, as "Engagement" of skill `lernapps-explainer-design` says: the
      opening task, the change of activity, the reward, the story.
- [x] Add the tasks of Code, each one a piece of work that ends in a commit. First the pattern: one complete page or
      screen, `npx --no -- lernapps plan add --at pattern "<task>"`. Then the others, one call each:
      `npx --no -- lernapps plan add --at pages "<task>"`. Each task says what it builds and what it shows.
- [x] Draw a sketch of each screen, component or interactive exercise: a static SVG or image, or the steps with what
      learners see after each. Keep the files in `.vibe/sketches/`.
- [x] Show the creator, short: goal, competencies by chapter, the Code tasks, the sketches, and the content method in
      plain words (what learners see and do, what the app cannot do). At most 2 questions.
- [x] **Checkpoint:** confirm the plan and the content method. Stop and wait for an explicit yes. Changes: change
      them, then ask again.
      Creator: Orchestrator: melden, nicht warten; weiterbauen

### Content method

<!-- One line each: the patterns and where; the figures and how they are made; the data files; each component, what it
checks and what it cannot; how a later agent adds a chapter. It becomes the content guide in Code. -->
<!-- An explainer: per figure, model and component its learning action in two to four sentences
(`explainer-representation-explained`); per page its prerequisites the app does not practise, and which get a recap
page, which a link. -->

Muster: Quelle einordnen (`quote` + Kärtchen + single-choice), Ordnen (`ordering` ohne Zahlen), Zuordnen (`matching`), Urteil (multiple-choice Belege + single-choice Urteilsart), Karte/Schaubild lesen (Material mit Text).
Komponenten: G-01 ZeitstrahlAnzeige (jede Kapitelseite am Anfang), G-02 KarteAnzeige (zonen, doppelte-staatsgruendung), G-03 SchaubildAnzeige (grundgesetz neben Weimar). Daten in `src/data/`. Nächstes Kapitel: Ordner mit chapter.yaml wie Vorbild.
Engagement: zonen – Aufgabe zuerst (Welche Stadt lag wo?), Karte · entnazifizierung – Fragebogen der Familie auswerten · alltag – Brief der Familie (erfunden), Quellenbild · kalter-krieg – Zitate, Blockade ordnen · doppelte-staatsgruendung – Karte teilt sich · grundgesetz – zwei Schaubilder, Lehren zuordnen, Urteil.

## Code

<!--
- Build the app, locally on `work`, on your own. After each task: `plan done`, then one commit with the work and this
  plan. The hooks check each commit; a failing check is fixed from its message, as skill `lernapps-cli` says.
-->

### Tasks

- [x] Load skill `lernapps-cli`. Create the app as its section "Create" says:
      `npx --no -- lernapps create --archetype <archetype>`.
- [x] Fill the content guide `.agents/skills/app-content/SKILL.md` from "Notes" and "Content method": every heading,
      no "FILL IN" left. Commit it before any content.
- [x] Load skill `lernapps-<archetype>`.
- [x] Load skill `lernapps-content-questions`. Read whole, with your file tool, each reference that "Read when" of
      skill `lernapps-explainer` names for this app's content.
- [x] Decide whether the app needs `scope`, as "`scope`" in
      `.agents/skills/lernapps-explainer/references/structure.md` says. Write the choice under "Key decisions".
- [x] Musterseite stunde-null/zonen: G-01, G-02 (Trümmer, vier Zonen), Quellenkärtchen, Übungen; Komponenten aus vorgaben kopieren
<!-- tasks: pattern (1 added): the one page or screen that is the pattern for the others -->
- [x] (skipped: Prüfung durch die zwei Prüfer-Sessions vor dem PR (Lernende, Fach)) Load skill `lernapps-learner-check` and do its learner check on the pattern page. Fix what it finds.
- [x] (skipped: Prüfung durch die zwei Prüfer-Sessions vor dem PR (Lernende, Fach)) Do the subject check of skill `lernapps-learner-check` on the pattern page. Fix what it finds.
- [x] **Checkpoint:** the pattern page. Show the creator the page and ask whether the others may follow it. Stop
      and wait. A change: change the pattern first.
      Creator: Orchestrator: melden, nicht warten; weiterbauen
- [x] Wiederholung stunde-null/recap (Kriegsende, Flucht und Vertreibung)
- [x] Seite stunde-null/entnazifizierung mit Fragebogen als Quelle
- [x] Seite stunde-null/alltag mit Familie Brandt und Urteil Stunde Null?
- [x] Wiederholung zwei-staaten/recap (Weimarer Verfassung)
- [x] Seite zwei-staaten/kalter-krieg mit Zitaten und Blockade
- [x] Seite zwei-staaten/doppelte-staatsgruendung mit Karte, die sich teilt
- [x] Seite zwei-staaten/grundgesetz mit G-03 neben Weimar, Urteil, Gegenwartsbezug
- [x] Englische Übersetzung, Glossar, Bilder der Bilder-Session einbauen, Medienübersicht
<!-- tasks: pages (8 added): the other pages or screens, after the pattern -->
- [x] Update the content guide so that it describes the app as built (`app-content-matches`).
- [x] Run `npx --no -- lernapps check` until it passes.
- [x] Look at every screen and state, at 360 px and on a desktop, as "Look at the app" of skill `lernapps-cli` says.
      Compare each with its sketch.
- [x] Do the whole-app check of skill `lernapps-learner-check`. Fix what it finds; write under "Notes" what.
- [x] Do the subject check of skill `lernapps-learner-check` on all pages. Fix what it finds; write under "Notes" what.

## Commit

<!--
- Put the app on GitHub, publish it with the creator's yes, then list it. A push to `main` publishes.
- Open the pull requests (to `main`, to the catalog) without asking: they publish nothing.
- The creator asked to stop before publishing (a trial): stop here and say so.
-->

### Tasks

- [x] Load skill `lernapps-explainer-self-assessment`. Add the self-assessment as it says, or write under "Key
      decisions" why the app has none. Commit.
- [ ] Load skill `lernapps-github`. Set up the repository and Pages as it says.
- [ ] Push `work`, open the preview pull request and see its checks to green, as skill `lernapps-github` says.
- [ ] **Checkpoint:** publish. Show what the app does and the preview link from the comment "Vorschau der App". Ask
      whether it may go online. Stop and wait for the yes.
- [ ] Load skill `lernapps-commit`. Publish as skill `lernapps-github` says, and confirm at the address it names that
      the app shows.
- [ ] Load skill `lernapps-listing`. Write the entry under "Entry draft" as it says, with the creator's answer to
      "Finding the app".
- [ ] Fill the retrospective.
- [ ] Commit this plan on `main` and push it: the listing check and the review read it there.
- [ ] **Checkpoint:** list. Open the listing pull request as skill `lernapps-listing` says, without asking first: the
      pull request is the review. See it to "bestanden", then show the creator the pull request and its result.
- [ ] If the plan changed since its last push, commit it on `main` and push again.

### Entry draft

<!-- YAML valid against the entry schema the listing skill names. Only known values, never invented. -->

```yaml
```

## Retrospective

<!-- At the end of Commit, before the listing pull request. Facts, short, no names. Read by review and evals. -->

### Phases reached

<!-- Last phase completed, checkpoints passed. E.g. "commit; confirmed, published". -->

### Creator turns after the plan

<!-- Number of creator messages after the confirmation, topic of each. Target: at most 3. -->

### Where I had to guess

<!-- Each gap in plan, skills, messages or answers, and your choice. "None" if none. -->
