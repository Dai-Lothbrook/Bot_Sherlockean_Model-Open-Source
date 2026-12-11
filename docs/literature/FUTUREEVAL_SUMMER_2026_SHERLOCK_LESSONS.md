# FUTUREEVAL SUMMER 2026 — RESULTADOS, SURVEY, ADVICE E TRANSFERÊNCIA PARA SHERLOCK

**Arquivo de memória de pesquisa, 11 dezembro 2026.** Reconstituição completa em conteúdo das conclusões e tabelas da resposta de análise da conversa (não reprodução literal de toda a formatação/UI). As interpretações Sherlock são hipóteses de projeto, não efeitos experimentais confirmados. **Fonte:** três publicações de Ben Wilson em 1º de dezembro de 2026.

## Fontes primárias

1. [FutureEval Summer 2026 Results: Pros Beat Bots, Gap Remains Small](https://www.metaculus.com/notebooks/46787/futureeval-summer-2026-results/)
2. [Summer 2026 FutureEval Bot Maker Survey Results](https://www.metaculus.com/notebooks/46788/summer-2026-futureeval-bot-maker-survey-results/)
3. [Forecasting Advice from Bot Makers to Bot Makers (Summer 2026)](https://www.metaculus.com/notebooks/46789/advice-from-bot-makers-summer-2026/)

## 1. Resultados: humanos, bots, agregação e ranking

- Torneio: **282 bots**, **326 questões pontuadas**; Pro team de **10 humanos** comparado com top-10 bots em **97 questões comparáveis**.
- Pros superaram equipe top-10 bots por **0,26 ponto por questão**, intervalo de confiança 95% **−6,47 a +5,96** para o head-to-head dos bots e **p=0,935** (não significativo). Pros venceram 60 das 97 questões e bots 37; a vantagem média quando os bots ganharam foi maior do que a vantagem média dos Pros quando ganharam.
- Spring 2026: bot team −1,25 versus Pros; Summer 2026: −0,26; diferença entre temporadas **não significativa (p=0,784)**. Não afirmar uma melhora de temporada estabelecida.
- **Quatro dos dez Pros** superaram todos os bots individualmente; seis Pros figuraram no top-10 agregado humano+bot.
- Equipe top-10 bots: **−0,26** versus Pros; conjunto de **274 bots**: **−12,08**. Equipes com **30 ou mais bots** foram significativamente inferiores à top-10; mais agentes não garante melhor previsão.
- **Oito dos dez** melhores bots eram hobbyistas. `laertes` primeiro (spot peer score médio 17,91), `futuresearch` segundo (17,80). Diferenças entre os melhores não estabelecem um líder inequívoco.
- Metaculus same-prompt bot destacado: `metac-claude-opus-4-8-high+asknews`; Spring **18/173 = top 10,4% ≈ 11%**; Summer **24/282 = top 8,5% ≈ 9%**. Isso **não** implica que cada usuário do template esteja no top 9%; é um exemplar operado pela Metaculus com modelo, pesquisa e configuração próprios.

### Desempenho de equipes

| Equipe | Head-to-head médio vs Pros | Leitura |
|---|---:|---|
| Top 10 bots | −0,26 | Próximo dos Pros; diferença não significativa |
| Todos os 274 bots analisados | −12,08 | Muito pior que top 10 |
| Bots individuais 1–10 | rankings distintos | Nenhum topo significativamente isolado |

## 2. Survey quantitativo: características correlacionadas com maior score

Survey teve 68 respostas; 55 bots no torneio principal; correlações calculadas para **46 bots** com pelo menos 100 questões pontuadas. Oito das 31 características testadas foram significativas nos procedimentos de múltiplas comparações indicados; 28 eram exploratórias, 3 hipóteses pré-comprometidas. **Correlação não implica causalidade**, seleção/confusão pode explicar parte dos achados.

| Característica | r | q ajustado | Significativo? |
|---|---:|---:|---|
| Modelo frontier em papel auxiliar | +0,54 | 0,007 | Sim |
| Custo por pergunta (ponto médio) | +0,51 | 0,008 | Sim |
| Data de lançamento do modelo final (flagship) | +0,44 | 0,026 | Sim |
| Número de chamadas LLM por pergunta | +0,44 | 0,026 | Sim |
| Usa web scraping | +0,43 | 0,026 | Sim |
| Usa 2–5 fontes de pesquisa | +0,42 | 0,026 | Sim, com ressalvas |
| Questões perdidas depois da primeira previsão | −0,40 | 0,026 | Sim |
| Usa modelo frontier para previsão final | +0,37 | 0,047 | Sim |
| Horas totais de desenvolvimento | +0,33 | 0,091 | Não |
| Ensemble com vários modelos | +0,33 | 0,091 | Não |
| Checa perguntas similares e mercados | +0,27 | 0,119 | Não; pré-comprometido |
| Extremiza previsões | −0,26 | 0,119 | Não; pré-comprometido |
| Usa MiniBench para design | +0,26 | 0,209 | Não |
| Testa com pastcasting | +0,23 | 0,263 | Não |
| Usa base rates explícitas | −0,22 | 0,263 | Não |

**Interpretações corretas:** (a) modelos frontier auxiliares, gasto e scraping são candidatos a experimentos, não atalhos com efeito causal provado; (b) 2–5 fontes não é stop rule universal; (c) mais budget deve ser avaliado por retorno marginal e classe de pergunta; (d) uso de base rate e pastcasting não ter correlação significativa não os invalida epistemologicamente, mas reforça a necessidade de medir sua execução real.

## 3. Bot maker advice — cinco temas

Foram 45 respondentes; análise temática feita com assistência de IA e relatos frequentemente anedóticos.

| Tema | Menções entre 45 | Aplicação Sherlock |
|---|---:|---|
| Avaliar alterações, backtests e inspeção de traces | 14 | Room 6A, Room 7, datasets e regressões |
| Pipeline simples e enxuto | 13 | V0.1 sem camadas supérfluas |
| Proteger extremos e caudas numéricas | 10 | Skill 6, formato/QA e payload |
| Submissão confiável e cobertura | 10 | Room 5, retries, polling, confirmação |
| Pesquisa relevante, validada e primária | 8 | Room 4B–4D, fonte primária, evidence cards |

Pontos singulares: base rate anterior à leitura de notícias; risco de parser truncar resposta; defaults neutros silenciosos; comparação de previsão submetida com previsão calculada.

## 4. O que já sabíamos, o que ganhou força e o que ficou aberto

**Confirmações compatíveis com nossas análises anteriores:** importância da integridade do alvo, pesquisa focal e fontes primárias, deduplicação de origem, prior antes da evidência corrente, confiabilidade e normalização de payload, cautela contra ensembles indiscriminados, calibração/clipping condicionais.

**Novos sinais da Summer:** r=0,54 de frontier supporting roles; r=0,51 para gasto por questão; web scraping r=0,43 com ajuste significativo; associação negativa com perda de cobertura; resultados diretos de equipes 30+ vs top-10; desempenho 24/282 do melhor same-prompt Metac bot.

**Não confirmado:** efeito causal de custo, web scraping, frontier model ou número de fontes. Não há indicação de que uma arquitetura particular supere um bom template em condições controladas; nem de que mais agentes melhorem previsão. Requer ablação.

## 5. Tabela de tradução para construção

| Achado | Room / responsável | Teste ou decisão prática | Prioridade |
|---|---|---|---|
| Scraping e documentos originais | 4B + 4C | Snippets versus fetch original, com cutoff e provenance | P0 |
| Recuperação especializada de registros/coortes | 4A/4B/4C | Exatidão de IDs, filtros, denominador, exclusões e cobertura | P0 |
| Pesquisa de qualidade, não volume | Skill 4 + Room 4 | Quality/coverage vs custo marginal e fontes independentes | P0 |
| Modelos frontier auxiliares | 4 e 5 | Parear modelo auxiliar forte vs econômico, mesma tarefa/cutoff | P1 |
| Maior custo correlacionado com score | 5C + Lab | Budget tiers e ganho marginal por dólar | P1 |
| Muitos bots prejudicam ensembles | Skill 6 + Runtime | 1, 2, 3 forecasters e shared vs isolated; não assumir ganho | P0 |
| Cobertura/polling/submissão | 5A/5B e adaptadores | Zero miss, retry com idempotência, readback e alertas | P0 |
| Traces e backtest | 6A + 7 | Corrigir uma falha e comprovar ausência de regressão | P0 |
| Tails estreitas, clipping | Skill 6 + adaptador | Quantis/CDF/PMF, tails, raw vs submitted; ablações | P1 |
| Bases históricas pré-news | Skill 3 | Leakage-free prior em replay histórico | P0 |

## 6. Integração com o sprint Sherlock

Ponto de chegada importante: `Question → ResolutionContract → routing → BaseRate/no-prior → ResearchRequest → retrieval → SourceProcessing → EvidenceCard → CausalModel/rivals → ProbabilityUpdate → ForecastOutput → normalized payload → submit/readback + traces`.

V0.1 deve provar **uma execução ponta a ponta** com inputs reprodutíveis antes de tentar provar superioridade competitiva. Mínimos: um caso registry/cohort, um oficial estatístico, um evento estratégico, um caso de falha de provedor e um caso de quantil/payload adversarial.

## 7. Status e governança

- Conclusões dos artigos são observações reportadas no FutureEval 2026; aplicações Sherlock são recomendações a testar.
- Salvar como memória documental de projeto; **não considerar automaticamente implementado**.
- Registrar patches efetivos em `HISTÓRICO_DE_VERSÕES_DOS_ROOMS.md` quando houver alteração dos Rooms.
- Ver também `GOOGLE_HARNESS_LESSONS.md` e `SHERLOCK_CONSOLIDADO_LICOES_DECISOES_IMPLEMENTACAO_2026-11-29.md`.
