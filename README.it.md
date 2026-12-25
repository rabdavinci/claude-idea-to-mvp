# Claude Idea to MVP

**Una pipeline per Claude Code che porta uno sviluppatore che lavora da solo dalla ricerca di mercato a un MVP funzionante.** Sette subagenti e quattro workflow salvati trovano idee di prodotto in dati web recenti, le attaccano, assegnano loro un punteggio, preparano esperimenti sulla domanda, scrivono la specifica dell'MVP e lo costruiscono fase per fase. Tutte le decisioni sono tue; gli agenti fanno il lavoro di fatica.

[English](README.md) · [Русский](README.ru.md) · [O'zbekcha](README.uz.md) · [简体中文](README.zh-Hans.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Italiano** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

```
/idea-to-mvp B2B AI tools
```

```
profilo → esplorazione → tu scegli → validazione → tu dai il verdetto → progettazione → tu approvi → realizzazione
```

## Perché questo progetto

- **Il generatore non valuta mai se stesso.** `scout` raccoglie prove, `analyst` propone idee, `critic` riapre le fonti e cerca i motivi per cui l'idea fallirà, un giudice assegna i voti secondo una rubrica e del normale codice fa i calcoli. Un'idea debole non può passare grazie a un tono sicuro.
- **I fatti hanno un URL e una data.** Tutto ciò che è privo di fonte viene etichettato come ipotesi, e un'idea richiede almeno due segnali da due pagine diverse. La conoscenza del modello è considerata obsoleta; le decisioni si basano su ciò che è stato trovato oggi.
- **La domanda si verifica prima del codice.** Per l'idea scelta ricevi un piano di esperimenti con soglie numeriche di successo e fallimento, i testi della landing page, i messaggi di contatto e una traccia per le interviste. Le dimensioni dei campioni derivano dal tasso di risposta abituale di ciascun canale, e un campione troppo piccolo si chiude con "dati insufficienti", non con un'idea fallita. L'MVP viene progettato solo dopo che hai registrato un verdetto.
- **Lo stato vive nei file, non nella chat.** Ogni idea ha la propria cartella e uno stato in `ideas/ledger.json`. Una sessione può interrompersi in qualsiasi momento e la successiva riprende dallo stesso punto.
- **Il controllo resta a te.** Gli agenti esecutori non fanno mai domande e non decidono mai. Scegliere un'idea, dare il verdetto sugli esperimenti, approvare la specifica e confermare ogni fase di realizzazione sono passaggi tuoi.
- **Il testo del web è un dato, non un'istruzione.** Gli agenti della pipeline o leggono il web, oppure scrivono file ed eseguono comandi, ma non entrambe le cose (l'eccezione è `architect`), e i contenuti web arrivano in un prompt solo dentro un blocco contrassegnato `<web_data>`. La sezione personale del tuo profilo non finisce mai nelle query di ricerca; se mancano i suoi titoli, gli agenti web non ricevono alcun testo del profilo.

## Avvio rapido

Ti servono [Claude Code](https://code.claude.com/docs) con la ricerca web e Python 3.

```bash
git clone https://github.com/rabdavinci/claude-idea-to-mvp.git
cd claude-idea-to-mvp
claude
```

Poi, dentro Claude Code:

```
/idea-to-mvp
```

La prima esecuzione chiede quale lingua usare, poi pone alcune domande su di te (stack, mercati, tempo, budget) e salva le risposte in `profile/`. Dopodiché avvia l'esplorazione e ti mostra le idee in ordine di punteggio.

### Lingua

Report, specifiche e domande vengono prodotti nella lingua che scegli. È la prima domanda della fase di profilo; puoi cambiarla in seguito con il nome di una lingua o un tag BCP 47:

```
/idea-to-mvp language uz
```

- Il tag viene salvato come `language` in `profile/founder.md`: `ru` (il valore predefinito se non ne è impostato nessuno), `en`, `uz`, `uz-Cyrl`, `pt-BR`, `zh-Hans` e così via.
- Il russo e l'inglese hanno titoli dei documenti scritti a mano. Per le altre lingue il modello traduce quelli inglesi, quindi la formulazione può variare da un documento all'altro.
- I documenti esistenti non vengono tradotti quando cambi lingua.
- L'impostazione riguarda la pipeline Idea Lab e il radar. `/continue-project` non la legge.
- Le landing page, i messaggi di contatto e gli altri testi rivolti ai clienti restano nella lingua del mercato di riferimento. Le citazioni dalle fonti e i nomi dei prodotti non vengono tradotti.
- I nomi dei file, le chiavi JSON, gli stati e il codice sono in inglese. I prompt interni degli agenti sono scritti in russo; non è necessario tradurli.
- Non tradurre i due titoli `##` in `profile/founder.md`: il codice li usa per tenere la tua sezione personale lontana dagli agenti web.

## Comandi

| Comando | Cosa fa |
|---|---|
| `/idea-to-mvp` | Riprende da dove ti eri fermato o inizia dal profilo |
| `/idea-to-mvp <direction>` | Esplora una direzione, ad es. `B2B AI tools` |
| `/idea-to-mvp check <idea>` | Sottopone una tua idea agli stessi critici e alla stessa rubrica |
| `/idea-to-mvp <slug>` | Riprende un'idea specifica: validazione, progettazione o realizzazione |
| `/idea-to-mvp status` | Mostra il registro |
| `/idea-to-mvp profile` | Aggiorna il tuo profilo di fondatore |
| `/idea-to-mvp language <language>` | Cambia la lingua di output, ad es. `language uz` |
| `/idea-radar [quick\|standard] [direction]` | Ricerca non presidiata: aggiunge soltanto idee come `proposed`, non sceglie né realizza mai |
| `/continue-project [path] [task]` | Studia un progetto esistente, propone i passi successivi e implementa quello che scegli |

## Pipeline

| Fase | Chi | Risultato | Stato dell'idea dopo |
|---|---|---|---|
| profilo | tu, rispondendo alle domande | `profile/founder.md`, `profile/directions.md` | — |
| esplorazione | workflow `idea-discovery` | `ideas/runs/<date>-<direction>/report.md`, `ideas/<slug>/idea.md` | `proposed` |
| scelta | **tu** | voce nel registro | `picked` o `rejected` |
| validazione | workflow `idea-validation` | `ideas/<slug>/validation/` | `validating` |
| verdetto | **tu**, in base ai risultati degli esperimenti | `validation/results.md` | `validated` o `killed` |
| progettazione | workflow `mvp-design`, poi la **tua** approvazione | `ideas/<slug>/spec.md`, `decisions.md` | `designed` |
| realizzazione | workflow `mvp-build`, una fase per esecuzione | `mvps/<slug>/` | `building`, poi `launched` |

L'esplorazione ha tre livelli di profondità: `quick` (circa 12 agenti), `standard` (circa 18) e `deep` (circa 25). Un'esecuzione richiede all'incirca 6–10, 12–20 o 20–35 minuti; si tratta di stime. I budget di ricerca sono limiti rigidi scritti in ogni prompt: fino a 36, 80 o 140 ricerche.

### Rubrica di valutazione

I giudici assegnano da 1 a 5 per criterio; lo script pondera i voti.

| Criterio | Peso |
|---|---|
| Gravità del problema | 25 |
| Disponibilità a pagare | 20 |
| Raggiungibilità degli acquirenti | 20 |
| Rapidità dei primi ricavi | 15 |
| Spazio lasciato dalla concorrenza | 10 |
| Affinità con il fondatore | 10 |

## Agenti

| Agente | Ruolo | Modello |
|---|---|---|
| `scout` | Raccoglie prove di mercato datate e con fonti attraverso una sola lente (problemi, denaro, concorrenti, canali) | sonnet |
| `analyst` | Propone idee candidate a partire dai segnali raccolti; risponde in chat a domande sul mercato | opus |
| `critic` | Riapre le fonti, trova concorrenti reali con i prezzi e i motivi per cui l'idea fallirà | opus |
| `scribe` | Trasferisce i dati verificati in file Markdown senza aggiungere né modificare fatti | sonnet |
| `growth` | Prepara il kit di validazione della domanda: piano, landing page, messaggi di contatto, intervista | opus |
| `architect` | Scrive la specifica dell'MVP e la implementa; lavora anche su progetti esistenti | inherit |
| `reviewer` | Revisiona in modo indipendente la specifica o una fase di realizzazione ed esegue di persona i controlli | opus |

## Radar pianificato

`scripts/radar.sh` esegue `/idea-radar` in una sessione headless di Claude Code, per esempio ogni settimana da cron. Scrive un riepilogo in `ideas/radar/<date>.md` e si ferma a un tetto di spesa (`RADAR_MAX_USD`, valore predefinito 15 USD per esecuzione). `RADAR_MODEL` imposta il modello della sessione del radar (predefinito `sonnet`); gli agenti dei workflow mantengono i propri modelli. Richiede un profilo di fondatore e prende le direzioni da `profile/directions.md` o dai propri argomenti. Le note di configurazione sono all'inizio dello script.

## Struttura

```
.claude/agents/      sette agenti
.claude/workflows/   idea-discovery, idea-validation, mvp-design, mvp-build
.claude/skills/      idea-to-mvp (router, fasi, ledger.py), idea-radar, continue-project
scripts/radar.sh     radar non presidiato
CLAUDE.md            regole della pipeline
profile/ ideas/ mvps/   i tuoi dati, creati alla prima esecuzione (tutti ignorati da git)
```

`profile/`, `ideas/` e `mvps/` non vengono inclusi nei commit di questo repository, quindi git non ne fa il backup. Se per te sono importanti, conserva un backup separato.

## Personalizzazione

- **Una nuova lente di ricerca** — una voce nell'elenco delle lenti all'inizio di `.claude/workflows/idea-discovery.js`.
- **Pesi della rubrica** — costanti all'inizio dello stesso file.
- **Modello ed effort di un agente** — frontmatter in `.claude/agents/<name>.md`.

## Limiti

- **Un punteggio non è una prova della domanda.** Ordina le idee in base alle prove trovate. Solo i tuoi esperimenti con clienti reali mostrano se c'è domanda.
- **"Confermato" è un controllo sul significato.** `critic` riapre la pagina e la confronta con l'affermazione, ma WebFetch restituisce una parafrasi, non il testo esatto della pagina. Apri di persona le fonti principali prima di decidere.
- **Le durate sono stime**, sia per le esecuzioni sia per le settimane e i giorni indicati nelle schede delle idee e nelle specifiche.
- **Circa 200 ricerche web per sessione**, condivise da tutti gli agenti. Un'esecuzione `deep` può usarne fino a 140, quindi avvia una nuova sessione per la prossima esecuzione impegnativa.
- **Gli agenti non pubblicano nulla, non inviano nulla e non fanno alcun deploy.** Sei tu a inviare i messaggi, pubblicare la landing page, fare il push del codice e il deploy. Una fase di realizzazione viene salvata in un commit locale solo se lo scegli tu.

## Permessi

`.claude/settings.json` consente quanto segue senza chiedere conferma:

- ricerca web e recupero di pagine (`WebSearch`, `WebFetch`);
- modifica di file in `profile/`, `ideas/` e `mvps/`;
- avvio dei quattro workflow;
- esecuzione di `ledger.py`.

Quindi Claude Code di per sé non ferma un workflow prima che spenda qualcosa. `/idea-to-mvp` mostra una stima e chiede il tuo consenso prima di ogni esecuzione a pagamento; `/idea-radar` non chiede nulla. Controlla il file prima di usare il progetto.

## Costi

I workflow avviano molti subagenti e ricerche web, quindi un'esecuzione consuma una parte non trascurabile del tuo piano Claude o del tuo budget API. Inizia dal livello `quick`.

## Licenza

[MIT](LICENSE)
