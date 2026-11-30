# SHERLOCK — Consolidado de lições, decisões, rubricas e implementação

**Data de consolidação:** 2026-11-29  
**Status:** documento de referência para revisão de contratos e implementação; **não** substitui os documentos canônicos, o código do repositório ou resultados experimentais.  
**Objetivo:** preservar ensinamentos extraídos das investigações de Bot Makers, Metaculus, FutureSearch, Mantic/Thinking Machines, AskNews, estudos do projeto e das decisões recentes sobre Sherlock. Traduzir esses ensinamentos em verificações, Skills, rubricas, políticas de custo e testes.

## 0. Fontes e níveis de evidência

**Fontes diretamente examinadas nesta consolidação:**

- `SHERLOCK_NOVE_LICOES_BOTS_E_TRANSFERENCIA.md` — nove lições, três bugs relatados por Signal2Noise e seis padrões de análises da Mantic.
- `SHERLOCK_GUIA_RESEARCH_MANTIC_S2.md` — especificação de pesquisa para contagens/coortes, fontes resolutivas, filtros e distribuições.
- `FORECASTING_METHOD_v0.1_REVISED.md` — rascunho metodológico local, oito macroetapas, trunk+branch, três dimensões `Format Adapter + Domain Profile + Depth Policy`.
- `Bot Advice Fall 2025 2 ADVICE.pdf` — conselhos e experiências autorrelatadas de criadores de bots.
- `Bot Maker Advice (Spring 2026) ADVICES.pdf` — respostas de 37 bot makers, com discordâncias e alertas sobre falta de A/B testing.
- `Search Provider Analysis.pdf` — análise de três temporadas e pesquisas sobre provedores.
- `Calibration Adjustment Analysis.pdf` — estratégias de recalibração e avaliação cronológica.
- `What AI Forecasting Strategy Works Best_ (Spring 2026 Survey Analysis) — EA Forum.pdf` — 33 comparações de características; nenhuma permanece significativa após ajuste múltiplo.
- `FUTURESEACH-Evaluating Strategic Reasoning in Forecasting Agents.pdf` — benchmarks históricos, erros de análise estratégica, limitações de julgamentos sobre rationales.
- `Training LLMs to Predict World Events (Guest Post with Mantic) - Thinking Machines Lab.pdf` — estudo anterior sobre especialização para forecasting, pesquisa e previsão.
- `AI forecasting in 2026 BIG ANALYSIS.pdf` — síntese secundária do ecossistema.

**Materiais discutidos anteriormente, mas não reextraídos integralmente nesta rodada:** postagem recente *Training a Scalable Forecasting Agent* (Mantic, novembro/2026), páginas DeepNews/TU Delft da AskNews, Harness² Google Research e os resultados da amostra de dez bots. Os trechos abaixo associados a esses materiais derivam das discussões anteriores e **devem ser revalidados no texto/código primário antes de virar norma vinculante ou alegação de benchmark**. O material Mantic sobre treinamento de LLMs acima é **outro artigo** e não deve ser confundido com o novo post.

**Tipos de afirmação:**
- **[E] Evidência direta:** descrições verificáveis em documentos, bugs relatados, desenho publicado ou teste controlado contextualizado.
- **[R] Recomendação:** escolha de arquitetura baseada nessas evidências, ainda não demonstrada superior para Sherlock.
- **[H] Hipótese:** efeito causal ou benefício quantitativo que exige experimento próprio.

Não interpretar comentário de bot como acesso a seu backend; nem convergence/JSD como acurácia; nem classificação corrente em torneio como prova permanente de competência.

---

## 1. Base metodológica: preservar o que já existe

O `FORECASTING_METHOD_v0.1_REVISED.md` declara oito etapas metodológicas e separa a **lógica epistemológica** da implementação. Antes de editar método ou schemas, conferir a versão canônica no GitHub e comparar com este rascunho. **Não inventar uma nona etapa nem duplicar Skills por domínio × formato.**

Arquitetura a preservar: `Format Adapter + Domain Profile + Depth Policy`; profundidade variável, tronco metodológico estável; Information Engine e Observability como serviços transversais; reforecasting e postmortem posteriores. O método tem de proteger interpretação da resolução, outside view/prior quando defensável, raciocínio causal mínimo, rival relevante, síntese probabilística, QA e rastreabilidade.

### Quatro pontos de falha crítica (hipótese 80/20)

1. **Target integrity:** variável resolutiva, critérios, unidade, universo, data, estado institucional, bins. Um erro invalida a pesquisa subsequente.
2. **Data integrity:** fonte resolutiva, snapshot, população, filtros, joins, status, cobertura e temporalidade.
3. **Probability integrity:** ponte observação → prior → mecanismo → cenário → atualização → distribuição; checar representações e coerência de quantis.
4. **Submission integrity:** preservar previsão interna → transformação → payload → valor efetivamente aceito/exibido.

**[H]** Esses pontos são candidatos a alavancas 80/20; não há prova de que gerem precisamente 80% de melhoria, nem garantia de superar 60–70% dos concorrentes.

---

## 2. Nove lições canônicas dos dois documentos do Sherlock (L1–L9)

| ID | Falha / melhor prática | Verificação operacional | Implementação | Evidência |
|---|---|---|---|---|
| **L1** | Mediana/modelo ≠ mediana enviada por normalização posterior | Comparar CDF, P10/P50/P90 e massa de cauda entre intenção, payload, plataforma | Room 5B + 8 + testes 7 | [E] bug relatado por Signal2Noise |
| **L2** | `% de variação` confundido com `% de probabilidade` | Tipar variável, unidade, interpretação, natureza do output em *cada* subforecast; não misturar objetos | Room 2/3 e agregador 5B | [E] relato |
| **L3** | Vários guardrails achatam distribuição | Salvar distribuição antes/depois de cada clipping, uniform mix, extremização; ablation por regra | 5B, 6A, 7 | [E] relato de melhoria em 61 questões reavaliadas pelo autor; não replicado aqui |
| **L4** | Prever outro objeto, registro ou transição | `target_spec` com inclusões/exclusões; validar contrato antes de recuperar evidências | Room 3 + 4A | [E] exemplos Mantic: matrícula planejada ≠ realizada; emissão ≠ aprovação; n_total ≠ n_tanker |
| **L5** | Usar proxy apesar de haver censo exato | Tentar recuperar coorte resolutiva: IDs, queries, filtros, contagens, cobertura; se inviável, etiquetar proxy | 4B/4C | [R] derivada de casos documentados; censos nos comentários não foram auditados |
| **L6** | Âncoras sobre universos/períodos incompatíveis | `anchor_register`: valor, unidade, base, data, janela, universo, cobertura, confiança e transformação | 4C/4D + Room 3 | [E/R] |
| **L7** | Pesquisa extensa ignora exceção que altera a conta | Busca adversarial por exclusões, correções, status, duplicatas e casos limítrofes, com efeito numérico | 4B/4C | [R] baseada em divergências observadas |
| **L8** | Evento real ≠ evento qualificado ≠ registro na fonte até corte | Modelar transições, publicação atrasada, atualização retroativa, status e snapshot | 3/4/5B | [E/R] |
| **L9** | Rationale interno ≠ previsão pontuada | `submission_diff`: intenção, objeto serializado, resposta da API, recuperação posterior; bloqueio de divergências materiais | 5B + 8 + 7 | [E] discrepâncias observadas; causa interna nem sempre conhecida |

**Seis objetos mínimos sugeridos pelo guia Mantic:**

- `target_spec`: tipo de questão, unidade, objeto, numerador/denominador, inclusão/exclusão, fonte, snapshot/cutoff, bins.
- `source_manifest`: URL/endpoint, parâmetros, filtros, status HTTP, paginação, versão, timestamp.
- `cohort_ledger`: IDs, contagens antes/depois de filtros, joins, duplicatas, estados e exceções.
- `anchor_register`: observação direta vs amostra vs proxy vs analogia; cobertura e comparabilidade.
- `scenario_bridge`: estoque presente + entradas − saídas ± reclassificações, lags, cenários, pesos e caudas.
- `submission_diff`: forecast planejado, distribuição pós-processada, payload e resultado confirmado.

Esses objetos podem ser **extensões de schemas existentes**, não necessariamente seis schemas novos. Auditar compatibilidade primeiro.

---

## 3. Dez lições adicionais recuperadas de Metaculus, Bot Makers e FutureSearch (L10–L19)

| ID | Lição | Implicação e destino | Cuidado epistemológico |
|---|---|---|---|
| **L10** | Pesquisa iterativa pode encontrar lacunas importantes | `research_gap_detector` em 4A/4B; refinamento de queries sob limite de custo | Não pesquisar sem objetivo ou indefinitely |
| **L11** | Não há vencedor universal de provedores | 4B escolher AskNews, Tavily, native web, API oficial conforme tipo de fonte; fallback com critério | Estudo não isolou um provedor superior consistentemente |
| **L12** | Diversidade de provedor ≠ independência de informação | 4C detectar republicação, origem compartilhada, mesmas séries, artigos derivados | Contagem de URLs não é contagem de evidências únicas |
| **L13** | Context engineering pode melhorar ou piorar síntese | 4D entregar EvidenceCards curtos, relevantes, com lacunas e conflitos; 5B auditar contexto | Volume textual não mede qualidade |
| **L14** | Mais papéis/forecasters podem adicionar ruído | 5B começar simples; preservar previsões individuais; 7 testar 1 vs 2 vs N | Depoimentos de makers são observacionais |
| **L15** | Calibração e extremização podem ajudar ou prejudicar | 6B/7 testar ajuste por forecaster e tipo com separação temporal, guardar transforms | Não ativar regras múltiplas arbitrariamente |
| **L16** | Vazamento de resolução e estado temporal causam erros extremos | 4C, 5B, 7 verificar `as_of`, estado aberto/fechado, isolamento de fontes futuras | Backtest contaminado não prova melhoria |
| **L17** | Agentes podem perder catalisadores políticos cruciais | 3/4A perguntar sobre incentivos, compromissos, mudanças estratégicas, rivais, pre-mortem | FutureSearch sugere mecanismo, não universalidade |
| **L18** | Contabilidade parcial dá falsa impressão de custo | 5C/6A separar research, reasoning, tools, retries, overhead e shared cost | Números de concorrentes nem sempre comparáveis |
| **L19** | Correlações de surveys não estabelecem receita causal | 6B classificar hipótese/evidência/replicação; 7 experimento controlado | Spring 2026: 33 testes, nenhum significativo após correção |

**Dados específicos a preservar:**

- `Search Provider Analysis`: Fall 2025, mais fontes/provedores de pesquisa associados a melhor resultado (`r ≈ 0,42`, `p ≈ 0,006` na amostra analisada); associação sujeita a confundidores e amostra pequena, não causalidade. Melhor provedor varia por temporada/modelo; até pesquisa ruim pode piorar forecast.
- `Bot Maker Advice (Spring 2026)`: alguns autores relataram regressão ao introduzir ensembles, agregação em log-odds, crowd blending ou extremização; outros recomendam diversidade de modelos. **Ablation** em vez de doutrina.
- `Bot Advice Fall 2025`: cautela com formatos numéricos, restrições temporais, previsão 99% sobre questão ainda aberta, limites de chamadas e submissão dentro do prazo.
- `FutureSearch BTF-2`: busca extensa não garante compreensão de incentivos; investigar catalisadores e cenários contrários. Analisar traces e não só racionales; cortes temporais herméticos são valiosos.
- `Calibration Adjustment Analysis`: técnicas como Platt scaling podem melhorar calibração em certos cenários; exigir bastante histórico, treinamento/teste em ordem temporal e análise por tipo de questão.

---

## 4. Lições Mantic — treinamento especializado, modelagem e orçamentos

### 4.1 Estudo anterior *Training LLMs to Predict World Events* (PDF efetivamente reexaminado)

O estudo descreve uma arquitetura com **pesquisa** e **predição**, uso de ferramentas e pós-treinamento de modelo para forecasting em perguntas binárias. Sua contribuição importante é distinguir aprendizagem de uma política de previsão da qualidade e custo da pesquisa que alimenta essa política. **Não** assumir que o modelo treinado desse estudo é o mesmo utilizado em toda temporada da Mantic ou no post novo.

### 4.2 *Training a Scalable Forecasting Agent* — achados discutidos previamente, revalidação pendente

- **[H/R]** Adotar uma Skill de **Quantitative Modeling & Selective Backtest**: consultar séries, calcular estimativas, testar modelos simples, comparar erros históricos, produzir incerteza e guardar código/artefato.
- **[H/R]** Pesquisa e julgamento devem interagir: forecaster pode sinalizar lacuna material ao Research Engine e pedir refinamento sob limites explícitos.
- **[H/R]** Economy/Standard/Deep precisam alterar **procedimento**, e não apenas o nome do modelo: profundidade das buscas, controle de exceções, modelagem Python e segundo forecaster são escolhas condicionais.
- **[H/R]** Avaliação de forecasting envolve ruído na recompensa de uma única resolução. Modelos de referência podem ajudar no laboratório, mas precisam ser tratados como referências falíveis, não ground truth.
- **[R]** Treinar pesos via RL não é requisito da V0.1. Aproveitar inicialmente capacidades por Skills, tools e harness, testando benefícios.

**O que muda na metodologia?** A modelagem quantitativa pode ser adicionada como *capacidade condicional dentro do tronco existente* (especialmente causal model / probability synthesis), não uma substituição das oito macroetapas.

---

## 5. AskNews, DeepNews e desenho do Room 4A–4D

**Lição central discutida:** DeepNews pode ser uma rota de pesquisa iterativa, sobretudo para notícias, relações entre atores e eventos; **não substitui consultas estruturadas** a NVD, EDGAR, DOIs ou séries oficiais. Seus recursos, preços, cobertura e formatos exatos devem ser confirmados na documentação/API atual antes de implementar.

### 5.1 Cinco famílias de *Source-Aware Research Skills*

| Família | Exemplo | Pesquisa adequada | Gate específico |
|---|---|---|---|
| **Event Intelligence** | guerras, decisões estratégicas, AI developments | AskNews/DeepNews, notícia, instituições primárias, idioma local, timelines | cobertura temporal, ator, catalisador, evidência contrária |
| **Official Statistics** | inflação, comércio, produção, emprego | APIs oficiais, série, revisão, sazonalidade, unidade | série correta, janela, definição, release date |
| **Registry & Cohort** | CVEs, DOI, filings, licenças, registros administrativos | filtros exatos, IDs, paginação, joins, status | coorte reproduzível; numerador/denominador |
| **Institutional Status** | lei, tratado, aprovação, implementação | ato e estágio formal, órgão competente, carimbo temporal | intenção ≠ aprovação ≠ publicação/entrada em vigor |
| **Sparse & Specialized** | evento local, dado inacessível, fonte nichada | descoberta da base, idioma local, amostra/proxy com cobertura declarada | transparência de ausência e erro de cobertura |

*Roteamento por estrutura informacional, não apenas por domínio.* Geopolítica pode exigir registro estruturado; economia pode exigir uma única fonte oficial. Domínio informa priors, fontes e falhas típicas, mas não substitui classificação da tarefa.

### 5.2 Responsabilidades e entregáveis

**4A — Research Request / Planning**
- Input: `QuestionSpec` / resolução tipada / cutoff / `execution_profile` / histórico permitido.
- Output: `ResearchRequest` com `target_spec`, famílias de fontes, perguntas informacionais, lacunas, critérios de sucesso e stop criteria.
- QA: o que conta e não conta; custo de buscar vs valor do dado; necessidade de censo, modelagem e atualização.

**4B — Search Provider / Tools**
- Provider registry + routing por tipo de fonte.
- Busca iterativa com query → resultado → gap → nova busca condicionada; APIs oficiais com paginação e filtros; DeepNews seletivo; idiomas locais.
- Fallback e stop rules: não gastar tudo tentando ultrapassar acesso bloqueado; documentar cobertura.

**4C — Processing / Validation**
- Deduplicação por fonte original; validação de timestamps, estados, amostras, joins e denominadores.
- Detectar conflitos de universos, documentos publicados após cutoff, eventos ainda não codificados e snapshots divergentes.
- Checagem de groundedness deterministicamente quando possível; judge semântico apenas quando necessário.

**4D — Evidence Delivery**
- Entregar EvidenceCards e `anchor_register`, `cohort_ledger`, `source_manifest`, lacunas remanescentes, `scenario_bridge` proposto, qualidade/confiança.
- Separar evidência central, de cauda, contextual, contrária e não utilizada; preservar referência para auditoria.

### 5.3 Research Evaluation Gate — do Texto 9

Avaliar cada pesquisa de acordo com a tarefa:
- **Groundedness:** cada afirmação material tem suporte recuperável?
- **Coverage:** fatos decisivos e filtros foram buscados?
- **Source quality:** fonte adequada ao contrato, não só primeiro link?
- **Exactness:** dados, unidades, períodos e contagens conferem?
- **Synthesis coherence:** conclusão pode ser reconstruída a partir dos dados?

Preferir validadores Python determinísticos para IDs, tipos, unidades, soma PMF, snapshots, datas e contagens. Utilizar LLM judge com rubricas por tarefa, calibrado periodicamente com avaliação humana. Um score alto de pesquisa **não** implica acurácia alta de forecast.

---

## 6. Harness, memória, versões e bifurcações

**Harness** é o conjunto de instruções, contexto, ferramentas, estado, roteamento, permissões, budgets, verificações, checkpoints, retries e adaptadores que transforma um modelo em sistema executor. Importância alta; ganho preditivo não garantido.

**Um Sherlock Core; três perfis prioritários:**

| Perfil | Diferença principal | Regra de proteção |
|---|---|---|
| `futureeval` | Adapter Metaculus, autonomia competitiva, formatos/metadados Metaculus | Sem intervenção humana não autorizada |
| `mantic` | Adapter e regras Mantic, pesquisa Registry & Cohort quando necessária, bins/JSD em experimentos | Mesmo alvo e PMF comparáveis; não forçar disagreement |
| `human_ai` | Gating humano, revisão de conflitos e etapas colaborativas, quando permitido | Não contaminar avaliações de bot autônomo |

**Finding JSD / Empirical AI Evaluation Lab**: perfis e instrumentação compartilhados, objetivos distintos. Descobrir disagreement não é o mesmo que maximizar precisão; selecionar tarefas via JSD requer distribuições comparáveis e controles contra divergência artificial. Reutilizar Research, Forecasting e Logs sem compartilhar indevidamente pesquisas entre forecasters experimentais independentes.

**Memória desde V0.1**: arquivos/registros canônicos e versionados de `run_id`, `question_id`, source timestamps, decisões, configuração, estado, bugs, patches, testes e rollbacks. Graphiti candidato para indexar relações e evolução temporal; não depender dele para recuperar o estado canônico nem atrasar lançamento. **Gotchas** = armadilhas conhecidas de variável, filtro, fonte, unidade, data, API, agregação e submissão.

**Harness² Google (discutido previamente, adoção futura)**: `Propose` alteração → `Probe` mesmo teste com alternativa → `Compose` manter/rejeitar/compor patch com teste de regressão; registrar as experiências em library versionada. A biblioteca não autoriza self-modifying production sem gate.

---

## 7. Cost Policy — arquitetura a aprovar, não orçamentos empiricamente validados

- **Research Budget:** busca, API, scraping autorizado, extração, consultas a registros, recuperação de séries, checagem de cobertura; DeepNews como escalation.
- **Reasoning Budget:** identificação de prior, causalidade, hipóteses, modelagem, segundo forecaster, synthesize e judge epistemológico.
- **Overhead/QA:** serialização, comunicação, retries, state persistence e contingência devem entrar no teto real.
- **Tiers iniciais propostos:** MiniBench US$0,10 por pergunta; Mantic US$0,10 como alvo; FutureEval Economy US$0,10 / Standard US$0,20–0,25 / Deep até US$0,40. **Alvos experimentais, não garantias.**
- **Classificação adaptativa:** ambiguidade resolutiva, facilidade do censo, fonte acessível, mudança de regime, volatilidade, importância de pesquisa nova, complexidade causal, necessidade de código, contradições, horizonte, deadline.
- **Regras duras:** preflight de gasto, reserva de retries, limite por ferramenta e por forecast, bloqueio ao exceder teto, logs reconciliados, falha segura quando faltarem dados essenciais.
- **Não** fixar 60% ou 80% para pesquisa como dogma; medir ganho marginal por unidade de custo nos backtests/experimentos.

---

## 8. Rubricas que devem nascer dos aprendizados

| Rubrica | Campos/gates sugeridos | Room owner | Método de avaliação |
|---|---|---|---|
| Resolution fidelity | alvo, objeto, unidade, corte, fonte, exclusões, bins | 3 / 4A | contrato + teste com casos limítrofes |
| Research appropriateness | fontes por tarefa, query, profundidade, lacunas, fallback | 4A/4B | cobertura vs golden facts |
| Cohort fidelity | IDs, filtros, joins, números antes/depois, faltantes, snapshot | 4B/4C | reexecutar consulta em base congelada |
| Evidence provenance | URLs, original, datas, cobertura, independência | 4C/4D | schema + auditoria amostral |
| Causal catalyst | incentivos, mudança estratégica, hipóteses rivais | 3/4A | judge + revisão humana calibrada |
| Probability coherence | prior, update, cenário, quantis, formato, extremos | 3/5B | checks + scoring posterior |
| Forecast / payload identity | antes/depois de normalização, API accepted, read-back | 5B/8 | round-trip automatizado |
| Cost / reliability | custo por estágio, 429, retries, deadline, missed submits | 5C/6A | logs e testes de falha |
| Experimental validity | dataset reservado, cutoff, seed, versões, controles, ablation | 6B/7 | auditoria de desenho e replicação |

Cada rubric precisa distinguir **verificação objetiva** de **avaliação subjetiva** e permitir `PASS / FAIL / UNKNOWN`, sem inventar resultado de judge onde faltou observação.

---

## 9. Testes iniciais para o Room 7 e ciclo pós-lançamento

| Teste | Pergunta que responde | Quando |
|---|---|---|
| **T1 — Smoke E2E** | Recebeu pergunta, pesquisou, sintetizou, gerou payload correto? | obrigatório antes de lançamento |
| **T2 — Research ON/OFF temporal** | Qual ganho de pesquisa atualizada vs base histórica? | piloto pastcasting |
| **T3 — Um vs dois forecasters** | Segundo julgador agrega ou repete? | piloto controlado |
| **T4 — Shared vs Hybrid** | Pesquisa independente adiciona ganho? | científico, depois de V0.1 |
| **T5 — Tiers de custo** | Onde está fronteira qualidade/custo? | após ter logs confiáveis |
| **T6 — Failure Injection** | 429, timeout, JSON, interrupção, credencial, cap, retry? | obrigatório antes de lançamento |
| **T7 — Robustez da evidência** | Duplicar fonte/contradizer sinal muda forecast de forma espúria? | científico |
| **T8 — Resolution/Submission Stress** | Unidades, datas, bins, PMF, read-back, formatos difíceis? | obrigatório antes de lançamento |

### Três modalidades de treinamento experimental (posteriores à V0.1)

- **PASTCASTING:** produzir previsões de datas passadas com corpus historicamente disponível (sem resolução futura), incluindo recuperações sem vazamento.
- **BACKTESTING:** confrontar previsões com resultados resolvidos, comparar versões e quantificar scores/calibração em holdouts cronológicos.
- **MINIBENCH:** participar de perguntas novas com custos, scheduler, operação e resultados reais, evitando atualizar método a partir de perguntas competitivas abertas quando regras não permitem.

**Regras anti-overfitting:** versionar prompts/provedores/inputs, registrar razão da alteração, usar partidas pareadas, separar desenvolvimento de avaliação, não tratar 20–30 forecasts como prova de pequenos ganhos.

---

## 10. Plano de implementação imediata — KEEP / PATCH / CREATE

| Ordem | Ação | O que preservar | Artefato/aceitação |
|---|---|---|---|
| **1** | Auditar Rooms 1, 2 e 3 e a versão canônica do Forecasting Method | oito etapas, Format + Domain + Depth, schemas e Skills existentes | `ROOM123_COMPATIBILITY_AUDIT.md`: KEEP/PATCH/MISSING com paths reais |
| **2** | Fechar 4A e reconciliar `ResearchRequest` com schemas atuais | sem duplicar `target_spec` ou `EvidenceCard` | contratos de alvo, source needs, stop criteria, coverage e testes |
| **3** | Implementar/ajustar 4B Source-Aware Router | providers e código já existentes; AskNews/Tavily | cinco rotas, escolha por fonte, fonte primária, acesso estrutural, idiomas, fallback, caps |
| **4** | Validar 4C→4D ponta a ponta e conectar a 5A/5B | processamento e evidência canônicos existentes | manifest/ledger/anchors, casos Mantic, coerência no ForecastRun |

**Após esses quatro:** 5C policy mínima + 5B error recovery; 6A traces simples; 7 testes T1/T6/T8; 8 Metaculus adapter e primeira submissão controlada. Mantic e Human–AI ficam como perfis, com validação de adapters posteriormente.

**Critério para não reabrir estudo indefinidamente:** cada mudança deve prevenir falha observável, respeitar contratos existentes ou gerar hipótese mensurável do laboratório. Complexidade precisa conquistar sua inclusão por teste.

---

## 11. Cinco decisões de projeto a registrar como decisão formal

1. **D-01 — Core compartilhado, perfis especializados:** FutureEval, Mantic e Human–AI compartilham método e infraestrutura; adaptar comportamento via configuração e adapter, não cópia completa.
2. **D-02 — Research por estrutura de fonte:** Room 4 passa a ter *Source-Aware Routing*, censo quando viável, busca iterativa com critérios, integridade temporal e evidências estruturadas.
3. **D-03 — Prioridade aos quatro pontos críticos:** integridade de alvo, dados, probabilidade e submissão; requisitos mínimos verificáveis antes do launch.
4. **D-04 — Budget adaptativo e mensurado:** separar pesquisa, raciocínio e overhead; teto por pergunta; nenhuma tese rígida de modelo/provedor/ensemble vencedor.
5. **D-05 — Evaluation Lab acoplado desde o início:** traces e versão dos experimentos agora; pastcasting/backtesting/MiniBench e Propose–Probe–Compose como melhoria posterior ao MVP.

**Próximo ponto de entrada:** auditoria rápida do **Room 3** e das interfaces com Rooms 1/2, depois implementação concentrada de **4A–4D**, retomada de **5A/5B/5C** e integração/QA dos **Rooms 6–8**.