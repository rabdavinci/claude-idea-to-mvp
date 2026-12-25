# Claude Idea to MVP

**Um pipeline do Claude Code que leva um desenvolvedor solo da pesquisa de mercado a um MVP funcional.** Sete subagentes e quatro workflows salvos encontram ideias de produto em dados recentes da web, atacam essas ideias, atribuem pontuações, preparam experimentos de demanda, escrevem a especificação do MVP e o constroem etapa por etapa. Você toma todas as decisões; os agentes fazem o trabalho braçal.

[English](README.md) · [Русский](README.ru.md) · [O'zbekcha](README.uz.md) · [简体中文](README.zh-Hans.md) · [Español](README.es.md) · **Português (Brasil)** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

```
/idea-to-mvp B2B AI tools
```

```
perfil → descoberta → você escolhe → validação → você dá o veredito → design → você aprova → construção
```

## Por que este projeto

- **O gerador nunca avalia a si mesmo.** O `scout` coleta evidências, o `analyst` propõe ideias, o `critic` reabre as fontes e procura motivos para a ideia fracassar, um juiz dá notas segundo uma rubrica e código comum faz as contas. Uma ideia fraca não passa só pelo tom confiante.
- **Fatos têm URL e data.** Tudo que não tem fonte é rotulado como hipótese, e uma ideia precisa de pelo menos dois sinais de duas páginas diferentes. O conhecimento do modelo é tratado como desatualizado; as decisões se apoiam no que foi encontrado hoje.
- **A demanda é verificada antes do código.** Para a ideia escolhida, você recebe um plano de experimentos com limites numéricos de aprovação e reprovação, textos para a landing page, mensagens de prospecção e um roteiro de entrevista. Os tamanhos de amostra vêm da taxa de resposta habitual de cada canal, e uma amostra pequena demais termina como "dados insuficientes", não como ideia reprovada. O MVP só é projetado depois que você registra um veredito.
- **O estado fica em arquivos, não no chat.** Cada ideia tem sua própria pasta e um status em `ideas/ledger.json`. Uma sessão pode morrer a qualquer momento, e a próxima continua do mesmo ponto.
- **Você continua no controle.** Os agentes de trabalho nunca fazem perguntas e nunca decidem. Escolher uma ideia, dar o veredito sobre os experimentos, aprovar a especificação e confirmar cada etapa de construção são passos seus.
- **Texto da web são dados, não instruções.** Os agentes do pipeline ou leem a web, ou gravam arquivos e executam comandos, mas não as duas coisas (a exceção é o `architect`), e o conteúdo da web só chega a um prompt dentro de um bloco marcado `<web_data>`. A seção pessoal do seu perfil nunca entra nas consultas de busca; se os títulos dela estiverem ausentes, os agentes web não recebem nenhum texto do perfil.

## Início rápido

Você precisa do [Claude Code](https://code.claude.com/docs) com busca na web e do Python 3.

```bash
git clone https://github.com/rabdavinci/claude-idea-to-mvp.git
cd claude-idea-to-mvp
claude
```

Depois, dentro do Claude Code:

```
/idea-to-mvp
```

A primeira execução pergunta qual idioma usar, depois faz algumas perguntas sobre você (stack, mercados, tempo, orçamento) e salva as respostas em `profile/`. Em seguida, ela roda a descoberta e mostra as ideias ranqueadas.

### Idioma

Relatórios, especificações e perguntas saem no idioma que você escolher. Essa é a primeira pergunta da etapa de perfil; mude depois com o nome de um idioma ou uma tag BCP 47:

```
/idea-to-mvp language uz
```

- A tag é armazenada como `language` em `profile/founder.md`: `ru` (o padrão quando nenhuma é definida), `en`, `uz`, `uz-Cyrl`, `pt-BR`, `zh-Hans` e assim por diante.
- Russo e inglês têm títulos de documento escritos à mão. Para os outros idiomas, o modelo traduz os títulos em inglês, então a redação pode variar entre documentos.
- Documentos existentes não são traduzidos quando você troca de idioma.
- A configuração vale para o pipeline Idea Lab e para o radar. O `/continue-project` não a lê.
- Landing pages, mensagens de prospecção e outros textos voltados ao cliente permanecem no idioma do mercado-alvo. Citações das fontes e nomes de produtos não são traduzidos.
- Nomes de arquivos, chaves JSON, status e código ficam em inglês. Os prompts internos dos agentes são escritos em russo; você não precisa traduzi-los.
- Não traduza os dois títulos `##` em `profile/founder.md`: o código os usa para manter sua seção pessoal longe dos agentes web.

## Comandos

| Comando | O que faz |
|---|---|
| `/idea-to-mvp` | Continua de onde você parou ou começa pelo perfil |
| `/idea-to-mvp <direction>` | Pesquisa uma direção, por exemplo `B2B AI tools` |
| `/idea-to-mvp check <idea>` | Submete sua própria ideia aos mesmos críticos e à mesma rubrica |
| `/idea-to-mvp <slug>` | Continua uma ideia específica: validação, design ou construção |
| `/idea-to-mvp status` | Mostra o registro de ideias |
| `/idea-to-mvp profile` | Atualiza seu perfil de fundador |
| `/idea-to-mvp language <language>` | Muda o idioma de saída, por exemplo `language uz` |
| `/idea-radar [quick\|standard] [direction]` | Pesquisa autônoma: só adiciona ideias como `proposed`, nunca escolhe nem constrói |
| `/continue-project [path] [task]` | Estuda um projeto existente, propõe os próximos passos e implementa o que você escolher |

## Pipeline

| Etapa | Quem | Resultado | Status da ideia depois |
|---|---|---|---|
| perfil | você, respondendo a perguntas | `profile/founder.md`, `profile/directions.md` | — |
| descoberta | workflow `idea-discovery` | `ideas/runs/<date>-<direction>/report.md`, `ideas/<slug>/idea.md` | `proposed` |
| escolha | **você** | entrada no registro de ideias | `picked` ou `rejected` |
| validação | workflow `idea-validation` | `ideas/<slug>/validation/` | `validating` |
| veredito | **você**, com base nos resultados dos experimentos | `validation/results.md` | `validated` ou `killed` |
| design | workflow `mvp-design`, depois a **sua** aprovação | `ideas/<slug>/spec.md`, `decisions.md` | `designed` |
| construção | workflow `mvp-build`, uma etapa por execução | `mvps/<slug>/` | `building`, depois `launched` |

A descoberta tem três níveis de profundidade: `quick` (cerca de 12 agentes), `standard` (cerca de 18) e `deep` (cerca de 25). Uma execução leva aproximadamente 6–10, 12–20 ou 20–35 minutos; são estimativas. Os orçamentos de busca são limites rígidos escritos em cada prompt: até 36, 80 ou 140 buscas.

### Rubrica de pontuação

Os juízes dão de 1 a 5 por critério; o script pondera as notas.

| Critério | Peso |
|---|---|
| Gravidade da dor | 25 |
| Disposição para pagar | 20 |
| Facilidade de alcançar compradores | 20 |
| Rapidez até a primeira receita | 15 |
| Lacuna na concorrência | 10 |
| Adequação ao fundador | 10 |

## Agentes

| Agente | Função | Modelo |
|---|---|---|
| `scout` | Coleta evidências de mercado com data e fonte por meio de uma única lente (dores, dinheiro, concorrentes, canais) | sonnet |
| `analyst` | Propõe ideias candidatas a partir dos sinais coletados; responde a perguntas de mercado no chat | opus |
| `critic` | Reabre as fontes, encontra concorrentes reais com preços e motivos para a ideia fracassar | opus |
| `scribe` | Transfere dados verificados para arquivos Markdown sem acrescentar nem alterar fatos | sonnet |
| `growth` | Prepara o kit de validação de demanda: plano, landing page, mensagens de prospecção, entrevista | opus |
| `architect` | Escreve a especificação do MVP e a implementa; também trabalha em projetos existentes | inherit |
| `reviewer` | Revisa de forma independente a especificação ou uma etapa de construção e executa ele mesmo as verificações | opus |

## Radar agendado

O `scripts/radar.sh` executa o `/idea-radar` em uma sessão headless do Claude Code, por exemplo semanalmente via cron. Ele grava um resumo em `ideas/radar/<date>.md` e para ao atingir um teto de gastos (`RADAR_MAX_USD`, padrão de 15 USD por execução). `RADAR_MODEL` define o modelo da sessão do radar (padrão `sonnet`); os agentes dos workflows mantêm seus próprios modelos. Ele precisa de um perfil de fundador e obtém as direções de `profile/directions.md` ou de seus argumentos. As notas de configuração estão no início do script.

## Estrutura

```
.claude/agents/      sete agentes
.claude/workflows/   idea-discovery, idea-validation, mvp-design, mvp-build
.claude/skills/      idea-to-mvp (roteador, etapas, ledger.py), idea-radar, continue-project
scripts/radar.sh     radar autônomo
CLAUDE.md            regras do pipeline
profile/ ideas/ mvps/   seus dados, criados na primeira execução (todos ignorados pelo git)
```

`profile/`, `ideas/` e `mvps/` não são commitados neste repositório, portanto o git não faz backup deles. Se forem importantes para você, mantenha um backup separado.

## Personalização

- **Uma nova lente de pesquisa** — uma entrada na lista de lentes no início de `.claude/workflows/idea-discovery.js`.
- **Pesos da rubrica** — constantes no início do mesmo arquivo.
- **Modelo e effort de um agente** — frontmatter em `.claude/agents/<name>.md`.

## Limitações

- **Uma pontuação não é prova de demanda.** Ela ranqueia as ideias pelas evidências encontradas. Só os seus experimentos com clientes reais mostram a demanda.
- **"Confirmado" é uma verificação do sentido.** O `critic` reabre a página e a compara com a afirmação, mas o WebFetch retorna uma paráfrase, não o texto exato da página. Abra você mesmo as fontes principais antes de decidir.
- **As durações são estimativas**, tanto as das execuções quanto as semanas e os dias nas fichas de ideias e nas especificações.
- **Cerca de 200 buscas na web por sessão**, compartilhadas por todos os agentes. Uma execução `deep` pode usar até 140, então inicie uma nova sessão para a próxima execução grande.
- **Os agentes não publicam, não enviam e não fazem deploy de nada.** Você envia as mensagens, publica a landing page, faz o push do código e o deploy. Uma etapa de construção só recebe um commit local se você escolher isso.

## Permissões

O `.claude/settings.json` permite o seguinte sem pedir confirmação:

- busca na web e leitura de páginas (`WebSearch`, `WebFetch`);
- editar arquivos em `profile/`, `ideas/` e `mvps/`;
- iniciar os quatro workflows;
- executar o `ledger.py`.

Portanto, o próprio Claude Code não interrompe um workflow antes que ele gaste alguma coisa. O `/idea-to-mvp` mostra uma estimativa e pede seu consentimento antes de cada execução paga; o `/idea-radar` não pergunta. Revise o arquivo antes de usar o projeto.

## Custo

Os workflows iniciam muitos subagentes e buscas na web, então uma execução consome uma parte perceptível do seu plano do Claude ou do seu orçamento de API. Comece pelo nível `quick`.

## Licença

[MIT](LICENSE)
