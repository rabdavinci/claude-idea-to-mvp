# Claude Idea to MVP

**Eine Claude-Code-Pipeline, die Solo-Entwickler von der Marktrecherche bis zum funktionierenden MVP bringt.** Sieben Subagenten und vier gespeicherte Workflows finden Produktideen in frischen Webdaten, nehmen sie kritisch auseinander, bewerten sie, bereiten Nachfrageexperimente vor, schreiben die MVP-Spezifikation und bauen das MVP Etappe für Etappe. Alle Entscheidungen triffst du, die Agenten erledigen die Kleinarbeit.

[English](README.md) · [Русский](README.ru.md) · [O'zbekcha](README.uz.md) · [简体中文](README.zh-Hans.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · **Deutsch** · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

```
/idea-to-mvp B2B AI tools
```

```
Profil → Recherche → du wählst aus → Validierung → du fällst das Urteil → Entwurf → du gibst frei → Build
```

## Warum gerade dieses Projekt

- **Der Generator bewertet sich nie selbst.** `scout` sammelt Belege, `analyst` schlägt Ideen vor, `critic` öffnet die Quellen erneut und sucht nach Gründen, warum die Idee scheitern wird, ein Juror vergibt Noten nach einem Bewertungsraster, und gerechnet wird mit ganz normalem Code. Eine schwache Idee kommt nicht durch, nur weil sie selbstsicher klingt.
- **Fakten haben eine URL und ein Datum.** Alles ohne Quelle wird als Hypothese gekennzeichnet, und eine Idee braucht mindestens zwei Signale von zwei verschiedenen Seiten. Modellwissen gilt als veraltet; Entscheidungen stützen sich auf das, was heute gefunden wurde.
- **Die Nachfrage wird vor dem Code geprüft.** Für eine ausgewählte Idee bekommst du einen Experimentplan mit numerischen Schwellenwerten für Bestehen und Scheitern, Texte für die Landingpage, Nachrichten für die Kontaktaufnahme und einen Interviewleitfaden. Die Stichprobengrößen ergeben sich aus der üblichen Antwortrate des jeweiligen Kanals, und eine zu kleine Stichprobe endet mit „nicht genug Daten“, nicht mit einer gescheiterten Idee. Das MVP wird erst entworfen, wenn du ein Urteil festgehalten hast.
- **Der Zustand liegt in Dateien, nicht im Chat.** Jede Idee hat einen eigenen Ordner und einen Status in `ideas/ledger.json`. Eine Sitzung kann jederzeit abbrechen, die nächste macht an derselben Stelle weiter.
- **Du behältst die Kontrolle.** Worker stellen nie Fragen und entscheiden nie. Die Auswahl einer Idee, das Urteil über die Experimente, die Freigabe der Spezifikation und die Bestätigung jeder Build-Etappe sind deine Schritte.
- **Webtext ist Daten, keine Anweisung.** Pipeline-Agenten lesen entweder das Web oder schreiben Dateien und führen Befehle aus, aber nicht beides (Ausnahme ist `architect`), und Webinhalte gelangen nur innerhalb eines gekennzeichneten `<web_data>`-Blocks in einen Prompt. Der persönliche Abschnitt deines Profils geht nie in Suchanfragen ein; fehlen die Überschriften des Profils, erhalten Web-Agenten überhaupt keinen Profiltext.

## Schnellstart

Du brauchst [Claude Code](https://code.claude.com/docs) mit Websuche sowie Python 3.

```bash
git clone https://github.com/rabdavinci/claude-idea-to-mvp.git
cd claude-idea-to-mvp
claude
```

Danach in Claude Code:

```
/idea-to-mvp
```

Beim ersten Lauf wirst du nach der gewünschten Sprache gefragt, danach folgen ein paar Fragen zu dir (Stack, Märkte, Zeit, Budget); die Antworten werden in `profile/` gespeichert. Anschließend läuft die Recherche, und du siehst die Ideen als Rangliste.

### Sprache

Berichte, Spezifikationen und Fragen erscheinen in jeder Sprache, die du wählst. Das ist die erste Frage der Profilphase; später änderst du die Sprache über ihren Namen oder ein BCP-47-Tag:

```
/idea-to-mvp language uz
```

- Das Tag steht als `language` in `profile/founder.md`: `ru` (Standard, wenn nichts gesetzt ist), `en`, `uz`, `uz-Cyrl`, `pt-BR`, `zh-Hans` und so weiter.
- Für Russisch und Englisch gibt es handgeschriebene Dokumentüberschriften. Für andere Sprachen übersetzt das Modell die englischen, daher kann der Wortlaut von Dokument zu Dokument abweichen.
- Bestehende Dokumente werden beim Umschalten nicht übersetzt.
- Die Einstellung gilt für die Idea-Lab-Pipeline und den Radar. `/continue-project` liest sie nicht.
- Landingpages, Nachrichten für die Kontaktaufnahme und andere Texte für Kunden bleiben in der Sprache des Zielmarkts. Quellenzitate und Produktnamen werden nicht übersetzt.
- Dateinamen, JSON-Schlüssel, Statuswerte und Code sind auf Englisch. Die internen Prompts der Agenten sind auf Russisch geschrieben; du musst sie nicht übersetzen.
- Übersetze die beiden `##`-Überschriften in `profile/founder.md` nicht: Anhand dieser Überschriften hält der Code deinen persönlichen Abschnitt von Web-Agenten fern.

## Befehle

| Befehl | Was er tut |
|---|---|
| `/idea-to-mvp` | Dort weitermachen, wo du aufgehört hast, oder mit dem Profil beginnen |
| `/idea-to-mvp <direction>` | Eine Richtung recherchieren, z. B. `B2B AI tools` |
| `/idea-to-mvp check <idea>` | Deine eigene Idee durch dieselben Kritiker und dasselbe Bewertungsraster schicken |
| `/idea-to-mvp <slug>` | Mit einer bestimmten Idee weitermachen: Validierung, Entwurf oder Build |
| `/idea-to-mvp status` | Das Ideenregister anzeigen |
| `/idea-to-mvp profile` | Dein Gründerprofil aktualisieren |
| `/idea-to-mvp language <language>` | Die Ausgabesprache ändern, z. B. `language uz` |
| `/idea-radar [quick\|standard] [direction]` | Unbeaufsichtigte Recherche: fügt nur Ideen als `proposed` hinzu, wählt nie aus und baut nie |
| `/continue-project [path] [task]` | Ein bestehendes Projekt untersuchen, nächste Schritte vorschlagen und den von dir gewählten umsetzen |

## Pipeline

| Phase | Wer | Ergebnis | Status der Idee danach |
|---|---|---|---|
| Profil | du, indem du Fragen beantwortest | `profile/founder.md`, `profile/directions.md` | — |
| Recherche | Workflow `idea-discovery` | `ideas/runs/<date>-<direction>/report.md`, `ideas/<slug>/idea.md` | `proposed` |
| Auswahl | **du** | Eintrag im Ideenregister | `picked` oder `rejected` |
| Validierung | Workflow `idea-validation` | `ideas/<slug>/validation/` | `validating` |
| Urteil | **du**, anhand der Experimentergebnisse | `validation/results.md` | `validated` oder `killed` |
| Entwurf | Workflow `mvp-design`, dann **deine** Freigabe | `ideas/<slug>/spec.md`, `decisions.md` | `designed` |
| Build | Workflow `mvp-build`, eine Etappe pro Lauf | `mvps/<slug>/` | `building`, dann `launched` |

Die Recherche hat drei Tiefenstufen: `quick` (etwa 12 Agenten), `standard` (etwa 18) und `deep` (etwa 25). Ein Lauf dauert ungefähr 6–10, 12–20 oder 20–35 Minuten; das sind Schätzwerte. Die Suchbudgets sind harte Obergrenzen, die in jedem Prompt stehen: bis zu 36, 80 oder 140 Suchen.

### Bewertungsraster

Die Juroren vergeben 1–5 pro Kriterium; das Skript gewichtet die Noten.

| Kriterium | Gewicht |
|---|---|
| Schwere des Problems | 25 |
| Zahlungsbereitschaft | 20 |
| Erreichbarkeit der Käufer | 20 |
| Tempo bis zum ersten Umsatz | 15 |
| Lücke im Wettbewerb | 10 |
| Passung zum Gründer | 10 |

## Agenten

| Agent | Rolle | Modell |
|---|---|---|
| `scout` | Sammelt datierte Marktbelege mit Quellen aus einer Perspektive (Probleme, Geld, Wettbewerber, Kanäle) | sonnet |
| `analyst` | Schlägt aus den gesammelten Signalen Ideenkandidaten vor; beantwortet Marktfragen im Chat | opus |
| `critic` | Öffnet die Quellen erneut, findet echte Wettbewerber mit Preisen und Gründe, warum die Idee scheitern wird | opus |
| `scribe` | Überträgt geprüfte Daten in Markdown-Dateien, ohne Fakten hinzuzufügen oder zu ändern | sonnet |
| `growth` | Bereitet das Paket zur Nachfragevalidierung vor: Plan, Landingpage, Kontaktaufnahme, Interview | opus |
| `architect` | Schreibt die MVP-Spezifikation und setzt sie um; arbeitet auch an bestehenden Projekten | inherit |
| `reviewer` | Prüft unabhängig die Spezifikation oder eine Build-Etappe und führt die Checks selbst aus | opus |

## Radar nach Zeitplan

`scripts/radar.sh` führt `/idea-radar` in einer Headless-Sitzung von Claude Code aus, zum Beispiel wöchentlich per Cron. Das Skript schreibt eine Zusammenfassung nach `ideas/radar/<date>.md` und stoppt bei einer Ausgabenobergrenze (`RADAR_MAX_USD`, standardmäßig 15 USD pro Lauf). `RADAR_MODEL` legt das Modell der Radar-Sitzung fest (Standard: `sonnet`); die Workflow-Agenten behalten ihre eigenen Modelle. Das Skript braucht ein Gründerprofil und übernimmt die Richtungen aus `profile/directions.md` oder aus seinen Argumenten. Hinweise zur Einrichtung stehen am Anfang des Skripts.

## Aufbau

```
.claude/agents/      sieben Agenten
.claude/workflows/   idea-discovery, idea-validation, mvp-design, mvp-build
.claude/skills/      idea-to-mvp (Router, Phasen, ledger.py), idea-radar, continue-project
scripts/radar.sh     unbeaufsichtigter Radar
CLAUDE.md            Regeln der Pipeline
profile/ ideas/ mvps/   deine Daten, beim ersten Lauf angelegt (alle per .gitignore ausgeschlossen)
```

`profile/`, `ideas/` und `mvps/` werden nicht in dieses Repository committet, Git sichert sie also nicht. Wenn sie dir wichtig sind, lege ein separates Backup an.

## Anpassen

- **Eine neue Recherche-Perspektive** — ein Eintrag in der Perspektivenliste am Anfang von `.claude/workflows/idea-discovery.js`.
- **Gewichte des Bewertungsrasters** — Konstanten am Anfang derselben Datei.
- **Modell und Effort eines Agenten** — Frontmatter in `.claude/agents/<name>.md`.

## Grenzen

- **Eine Punktzahl ist kein Nachfragebeweis.** Sie ordnet Ideen nach den gefundenen Belegen. Nachfrage zeigen nur deine Experimente mit echten Kunden.
- **„Bestätigt“ ist eine sinngemäße Prüfung.** `critic` öffnet die Seite erneut und vergleicht sie mit der Behauptung, aber WebFetch liefert eine Nacherzählung, nicht den genauen Seitentext. Öffne die wichtigsten Quellen selbst, bevor du entscheidest.
- **Zeitangaben sind Schätzwerte**, sowohl für Läufe als auch für die Wochen und Tage in Ideenkarten und Spezifikationen.
- **Etwa 200 Websuchen pro Sitzung**, die sich alle Agenten teilen. Ein einziger `deep`-Lauf kann bis zu 140 verbrauchen, starte für den nächsten großen Lauf also eine neue Sitzung.
- **Agenten veröffentlichen, versenden und deployen nichts.** Du verschickst die Nachrichten, veröffentlichst die Landingpage, pushst den Code und deployst ihn. Eine Build-Etappe wird nur dann lokal committet, wenn du dich dafür entscheidest.

## Berechtigungen

`.claude/settings.json` erlaubt Folgendes ohne Rückfrage:

- Websuche und Abruf von Seiten (`WebSearch`, `WebFetch`);
- Bearbeiten von Dateien in `profile/`, `ideas/` und `mvps/`;
- Starten der vier Workflows;
- Ausführen von `ledger.py`.

Claude Code selbst hält einen Workflow also nicht an, bevor er etwas ausgibt. `/idea-to-mvp` zeigt vor jedem kostenpflichtigen Lauf eine Schätzung und bittet um deine Zustimmung; `/idea-radar` fragt nicht. Sieh dir die Datei an, bevor du das Projekt nutzt.

## Kosten

Workflows starten viele Subagenten und Websuchen, ein Lauf verbraucht daher einen spürbaren Teil deines Claude-Abos oder API-Budgets. Beginne mit der Stufe `quick`.

## Lizenz

[MIT](LICENSE)
