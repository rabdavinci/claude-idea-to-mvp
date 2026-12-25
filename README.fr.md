# Claude Idea to MVP

**Un pipeline Claude Code qui mène un développeur solo de l'étude de marché à un MVP fonctionnel.** Sept sous-agents et quatre workflows enregistrés trouvent des idées de produit dans des données web récentes, les attaquent, les notent, préparent des expériences pour tester la demande, rédigent la spécification du MVP et le construisent étape par étape. Vous prenez toutes les décisions ; les agents font le travail de terrain.

[English](README.md) · [Русский](README.ru.md) · [O'zbekcha](README.uz.md) · [简体中文](README.zh-Hans.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · **Français** · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

```
/idea-to-mvp B2B AI tools
```

```
profil → exploration → vous choisissez → validation → vous rendez le verdict → conception → vous approuvez → construction
```

## Pourquoi ce projet

- **Le générateur ne se note jamais lui-même.** `scout` recueille des preuves, `analyst` propose des idées, `critic` rouvre les sources et cherche les raisons pour lesquelles l'idée échouera, un juge attribue des notes selon une grille, et du code ordinaire fait les calculs. Une idée faible ne peut pas passer grâce à un ton assuré.
- **Les faits ont une URL et une date.** Tout ce qui n'a pas de source est étiqueté comme hypothèse, et une idée a besoin d'au moins deux signaux provenant de deux pages différentes. Les connaissances du modèle sont considérées comme périmées ; les décisions reposent sur ce qui a été trouvé aujourd'hui.
- **La demande est vérifiée avant le code.** Pour l'idée choisie, vous obtenez un plan d'expériences avec des seuils chiffrés de réussite et d'échec, les textes de la landing page, des messages de prospection et un guide d'entretien. La taille des échantillons découle du taux de réponse habituel de chaque canal, et un échantillon trop petit donne « données insuffisantes », et non une idée en échec. Le MVP n'est conçu qu'une fois que vous avez enregistré un verdict.
- **L'état est conservé dans des fichiers, pas dans le chat.** Chaque idée a son propre dossier et un statut dans `ideas/ledger.json`. Une session peut s'interrompre à tout moment, et la suivante reprend au même endroit.
- **Vous gardez le contrôle.** Les agents d'exécution ne posent jamais de questions et ne décident jamais. Choisir une idée, rendre le verdict sur les expériences, approuver la spécification et confirmer chaque étape de construction sont des actions qui vous reviennent.
- **Le texte du web est une donnée, pas une instruction.** Les agents du pipeline soit lisent le web, soit écrivent des fichiers et exécutent des commandes, mais pas les deux (l'exception est `architect`), et le contenu web n'arrive dans un prompt qu'à l'intérieur d'un bloc balisé `<web_data>`. La section personnelle de votre profil n'entre jamais dans les requêtes de recherche ; si ses titres sont absents, les agents web ne reçoivent aucun texte du profil.

## Démarrage rapide

Il vous faut [Claude Code](https://code.claude.com/docs) avec la recherche web, ainsi que Python 3.

```bash
git clone https://github.com/rabdavinci/claude-idea-to-mvp.git
cd claude-idea-to-mvp
claude
```

Ensuite, dans Claude Code :

```
/idea-to-mvp
```

La première exécution demande quelle langue utiliser, puis pose quelques questions sur vous (stack, marchés, temps, budget) et enregistre les réponses dans `profile/`. Elle lance ensuite l'exploration et vous présente les idées classées.

### Langue

Les rapports, les spécifications et les questions sont produits dans la langue de votre choix. C'est la première question de l'étape de profil ; vous pouvez la changer plus tard avec un nom de langue ou une étiquette BCP 47 :

```
/idea-to-mvp language uz
```

- L'étiquette est enregistrée sous `language` dans `profile/founder.md` : `ru` (la valeur par défaut si aucune n'est définie), `en`, `uz`, `uz-Cyrl`, `pt-BR`, `zh-Hans`, etc.
- Le russe et l'anglais disposent de titres de document rédigés à la main. Pour les autres langues, le modèle traduit les titres anglais ; la formulation peut donc varier d'un document à l'autre.
- Les documents existants ne sont pas traduits quand vous changez de langue.
- Ce réglage couvre le pipeline Idea Lab et le radar. `/continue-project` ne le lit pas.
- Les landing pages, les messages de prospection et les autres textes destinés aux clients restent dans la langue du marché cible. Les citations des sources et les noms de produits ne sont pas traduits.
- Les noms de fichiers, les clés JSON, les statuts et le code sont en anglais. Les prompts internes des agents sont rédigés en russe ; vous n'avez pas besoin de les traduire.
- Ne traduisez pas les deux titres `##` de `profile/founder.md` : le code s'en sert pour tenir votre section personnelle à l'écart des agents web.

## Commandes

| Commande | Effet |
|---|---|
| `/idea-to-mvp` | Reprend là où vous vous êtes arrêté, ou commence par le profil |
| `/idea-to-mvp <direction>` | Étudie une direction, p. ex. `B2B AI tools` |
| `/idea-to-mvp check <idea>` | Soumet votre propre idée aux mêmes critiques et à la même grille |
| `/idea-to-mvp <slug>` | Reprend une idée précise : validation, conception ou construction |
| `/idea-to-mvp status` | Affiche le registre |
| `/idea-to-mvp profile` | Met à jour votre profil de fondateur |
| `/idea-to-mvp language <language>` | Change la langue de sortie, p. ex. `language uz` |
| `/idea-radar [quick\|standard] [direction]` | Recherche sans surveillance : ajoute seulement des idées au statut `proposed`, ne choisit et ne construit jamais |
| `/continue-project [path] [task]` | Étudie un projet existant, propose les prochaines étapes et réalise celle que vous choisissez |

## Pipeline

| Étape | Qui | Résultat | Statut de l'idée ensuite |
|---|---|---|---|
| profil | vous, en répondant aux questions | `profile/founder.md`, `profile/directions.md` | — |
| exploration | workflow `idea-discovery` | `ideas/runs/<date>-<direction>/report.md`, `ideas/<slug>/idea.md` | `proposed` |
| choix | **vous** | entrée dans le registre | `picked` ou `rejected` |
| validation | workflow `idea-validation` | `ideas/<slug>/validation/` | `validating` |
| verdict | **vous**, d'après les résultats des expériences | `validation/results.md` | `validated` ou `killed` |
| conception | workflow `mvp-design`, puis **votre** approbation | `ideas/<slug>/spec.md`, `decisions.md` | `designed` |
| construction | workflow `mvp-build`, une étape par exécution | `mvps/<slug>/` | `building`, puis `launched` |

L'exploration propose trois niveaux de profondeur : `quick` (environ 12 agents), `standard` (environ 18) et `deep` (environ 25). Une exécution prend à peu près 6–10, 12–20 ou 20–35 minutes ; ce sont des estimations. Les budgets de recherche sont des limites strictes inscrites dans chaque prompt : jusqu'à 36, 80 ou 140 recherches.

### Grille de notation

Les juges attribuent de 1 à 5 par critère ; le script pondère les notes.

| Critère | Poids |
|---|---|
| Gravité du problème | 25 |
| Disposition à payer | 20 |
| Accessibilité des acheteurs | 20 |
| Rapidité des premiers revenus | 15 |
| Espace laissé par la concurrence | 10 |
| Adéquation avec le fondateur | 10 |

## Agents

| Agent | Rôle | Modèle |
|---|---|---|
| `scout` | Recueille des preuves de marché datées et sourcées sous un seul angle (problèmes, argent, concurrents, canaux) | sonnet |
| `analyst` | Propose des idées candidates à partir des signaux recueillis ; répond aux questions de marché dans le chat | opus |
| `critic` | Rouvre les sources, trouve de vrais concurrents avec leurs prix et les raisons pour lesquelles l'idée échouera | opus |
| `scribe` | Transfère les données vérifiées dans des fichiers Markdown sans ajouter ni modifier de faits | sonnet |
| `growth` | Prépare le kit de validation de la demande : plan, landing page, messages de prospection, entretien | opus |
| `architect` | Rédige la spécification du MVP et l'implémente ; travaille aussi sur des projets existants | inherit |
| `reviewer` | Examine de façon indépendante la spécification ou une étape de construction et exécute lui-même les vérifications | opus |

## Radar planifié

`scripts/radar.sh` exécute `/idea-radar` dans une session Claude Code headless, par exemple chaque semaine depuis cron. Il écrit une synthèse dans `ideas/radar/<date>.md` et s'arrête à un plafond de dépenses (`RADAR_MAX_USD`, 15 USD par exécution par défaut). `RADAR_MODEL` définit le modèle de la session du radar (`sonnet` par défaut) ; les agents des workflows conservent leurs propres modèles. Il nécessite un profil de fondateur et prend les directions dans `profile/directions.md` ou dans ses arguments. Les notes d'installation se trouvent en haut du script.

## Organisation

```
.claude/agents/      sept agents
.claude/workflows/   idea-discovery, idea-validation, mvp-design, mvp-build
.claude/skills/      idea-to-mvp (routeur, étapes, ledger.py), idea-radar, continue-project
scripts/radar.sh     radar sans surveillance
CLAUDE.md            règles du pipeline
profile/ ideas/ mvps/   vos données, créées à la première exécution (toutes ignorées par git)
```

`profile/`, `ideas/` et `mvps/` ne sont pas commités dans ce dépôt, donc git ne les sauvegarde pas. S'ils comptent pour vous, conservez une sauvegarde séparée.

## Personnalisation

- **Un nouvel angle de recherche** — une entrée dans la liste des angles en haut de `.claude/workflows/idea-discovery.js`.
- **Poids de la grille** — constantes en haut du même fichier.
- **Modèle et effort d'un agent** — frontmatter dans `.claude/agents/<name>.md`.

## Limites

- **Un score n'est pas une preuve de demande.** Il classe les idées selon les preuves trouvées. Seules vos expériences avec de vrais clients montrent la demande.
- **« Confirmé » désigne une vérification du sens.** `critic` rouvre la page et la compare à l'affirmation, mais WebFetch renvoie une reformulation, pas le texte exact de la page. Ouvrez vous-même les sources clés avant de décider.
- **Les durées sont des estimations**, aussi bien pour les exécutions que pour les semaines et les jours indiqués dans les fiches d'idées et les spécifications.
- **Environ 200 recherches web par session**, partagées entre tous les agents. Une exécution `deep` peut en utiliser jusqu'à 140 ; ouvrez donc une nouvelle session pour la prochaine grosse exécution.
- **Les agents ne publient, n'envoient et ne déploient rien.** C'est vous qui envoyez les messages, publiez la landing page, poussez le code et le déployez. Une étape de construction n'est commitée localement que si vous le choisissez.

## Autorisations

`.claude/settings.json` autorise les actions suivantes sans demande de confirmation :

- recherche web et récupération de pages (`WebSearch`, `WebFetch`) ;
- modification de fichiers dans `profile/`, `ideas/` et `mvps/` ;
- lancement des quatre workflows ;
- exécution de `ledger.py`.

Claude Code n'arrête donc pas de lui-même un workflow avant qu'il ne dépense quoi que ce soit. `/idea-to-mvp` affiche une estimation et demande votre accord avant chaque exécution payante ; `/idea-radar` ne demande rien. Examinez ce fichier avant d'utiliser le projet.

## Coût

Les workflows lancent de nombreux sous-agents et recherches web ; une exécution consomme donc une part notable de votre forfait Claude ou de votre budget API. Commencez par le niveau `quick`.

## Licence

[MIT](LICENSE)
