# HISTÓRICO DE VERSÕES DOS ROOMS

**SHERLOCK FORECASTING SYSTEM — Registro canônico de alterações nos Rooms**  
**Criado:** 2026-11-30  
**Finalidade:** registrar evoluções documentais, metodológicas, de schemas, códigos, testes e integração. Este arquivo complementa — não substitui — o histórico Git.

## Convenção para todas as mudanças futuras

Ao alterar qualquer Room, acrescentar uma nova entrada na seção daquele Room, com:
- **Data / versão** — data, versão anterior → nova versão e estado (draft, reviewed, tested, frozen).
- **Tipo** — ADD / CHANGE / REMOVE / FIX / TEST / DEFER.
- **Arquivos** — paths concretos modificados.
- **Antes → Depois** — mudanças concretas, inclusive o que foi removido ou mantido.
- **Justificativa / impactos** — motivo científico ou operacional, dependências e riscos.
- **Verificação** — testes executados e resultados, ou testes pendentes.
- **Rastreabilidade** — hashes de commits/PR, quando disponíveis.
- **Pendências** — implementação posterior, aprovação ou pontos de rollback.

Não reescrever entradas antigas; acrescentar entradas novas mesmo para reverter uma alteração. Não registrar como testado algo que foi apenas editado.

---

## ROOM 0 / ROOM 1 — Fundamentos, missão, Constituição e Forecasting Method

### 2026-11-30 — R1-A / R1-B: Interfaces de pesquisa e perfis de execução

**Estado:** documentação atualizada; método fundamental preservado.  
**Tipo:** ADD (clarificação); nenhum estágio removido.  
**Arquivo:** `docs/architecture/FORECASTING_METHOD.md` (nova seção 16).

**Antes:** o método declarava o Information Engine transversal, mas não explicava em seção própria o handoff exato entre necessidades das Skills e `ResearchRequest`; perfis distintos estavam descritos de forma distribuída.

**Depois:**
1. **R1-A:** explicita `Skill → information need → Room 4A ResearchRequest → 4B Retrieval → 4C Processing → 4D EvidenceCard → Skill/Runtime`; distingue fonte de resolução, fonte informacional e fonte histórica; pesquisa não modifica probabilidade.
2. **R1-B:** explicita o Core comum com perfis FutureEval, Mantic, Human–AI e JSD Simulation; formatos, autonomia, pesquisa isolada/compartilhada e orçamentos pertencem à configuração, sem alterar as oito etapas.
3. Mantidos: Mission, Constitution, oito macroetapas e regra do prior antes da evidência corrente.

**Justificativa:** alinhar o método com a implementação real de 4A–4D e impedir duplicações por torneio.  
**Validação:** revisão textual e inspeção de contratos; testes runtime end-to-end não realizados.  
**Commit:** `cb329f5e7eb9115446a9ff6745d9869f2009c499`.

---

## ROOM 2 — Ontologia, schemas e integridade

### 2026-11-30 — R2-A: CausalModel explícito

**Estado:** schema e fixture criados; testes adicionados ao repositório.  
**Tipo:** ADD (schema).  
**Arquivos:**
- `schemas/causal_model_RE.schema.json`
- `examples/synthetic/causal_model_01.json`
- `schemas/README.md`
- `tests/test_schemas_profiles.py`

**Antes:** havia 12 schemas; `causal_model` era referenciado por outros artefatos, mas não possuía contrato formal publicado.

**Depois:** 13 schemas; objeto opcional e versionado com identidade, escopo, mecanismos, nodes, links e status epistemológicos, limitações e evidências. Suas relações descrevem hipóteses, não causalidade comprovada. Criado exemplo sintético e atualizado o inventário/testes para 13 schemas.

**Justificativa:** garantir que modelos causais possam ser trocados entre Skills, Runtime e laboratório sem depender de texto solto.  
**Validação:** testes e fixture escritos; execução integral da suite pendente em ambiente com dependências.

### 2026-11-30 — R2-B: Metadados experimentais opcionais

**Estado:** contrato atualizado sem breaking change intencional.  
**Tipo:** ADD (campo opcional).  
**Arquivo:** `schemas/forecast_run_RE.schema.json`.

**Antes:** `ForecastRun` já guardava system_identity, versions, routing, information_cutoff_at, custo, latência, tool count e extensions; não distinguia explicitamente modo de isolamento de pesquisa e arm experimental.

**Depois:** campo opcional `experimental_context` com `execution_profile`, `research_isolation_mode` (shared/isolated/hybrid), `experiment_id`, `experiment_arm`, `experiment_config_reference` e `experiment_config_hash`. Registros antigos sem esse campo continuam válidos.

**Justificativa:** rastreabilidade de pesquisas compartilhadas/isoladas e comparações Finding JSD.  
**Validação:** teste de fixture normal/experimental e modo inválido foi adicionado; execução da suite pendente.  
**Commit:** `df6fb6eea8bdb05ae815a115bf6b3f06dcf81ba7`.

### 2026-11-30 — R2-C: Integridade quantitativa, contrato e testes

**Estado:** contrato inspecionado; testes iniciais adicionados; validação semântica operacional ainda pendente.  
**Tipo:** TEST / DOCUMENT (sem alteração dos formatos de ForecastOutput/ResolutionContract).  
**Arquivos:** `tests/test_schemas_profiles.py`, `schemas/README.md`, `README.md`.

**Antes:** `ResolutionContract` já incluía exclusões/inclusões; `ForecastOutput` já distinguia raw, final e submitted. A documentação informava que validação de ordenação de quantis era downstream.

**Depois:** testes de presença das propriedades contratuais e exemplo de checagem determinística para quantis monótonos; teste de rejeição de CausalModel sem mechanisms; README e inventário atualizados. Não alteramos as estruturas numéricas existentes nem criamos uma ontologia paralela.

**Importante:** os testes locais de contrato *não* equivalem a validação real de unidade, população, bins, CDF, PMF, sum-to-one e round-trip de submissão. Essas verificações precisam ser conectadas ao Runtime/adaptador e testadas com payloads reais e simulados.

**Justificativa:** evitar duplicação e começar a testar invariantes, antes de estender schemas indiscriminadamente.  
**Validação:** alterações de testes versionadas; suíte completa ainda não executada neste ambiente.  
**Commits relevantes:** `51231c3da35c2d8e52d82d94d769d3b2bba3cce4`, `5474165aa185a0011d37f8fb60b98e10921927dd`, `f13a68dcd5b0f9c02275ecc001b1834edcd8e4ee`, `1caf05a376fdad05760aaa66f2197706db2b0950`, `71bcc9607781a6c02b50d6e2f0f54124ff52ab7a`.

---

## ROOM 3 — Skills

**2026-11-30 — Sem alteração nesta rodada.** Skills locais 3–5 aguardam recuperação/inspeção; preservar artefatos existentes. Não registrar mudanças apenas propostas como executadas.


### 2026-11-30 — R3-P1: Plano de fechamento das sete Skills e interfaces especializadas (PROPOSTO)

**Data / versão / estado:** 2026-11-30; drafts Round A/B atuais → revisão planejada; **PROPOSED / NOT IMPLEMENTED / NOT TESTED / NOT FROZEN**. Nenhuma Skill foi alterada por esta entrada.  
**Tipo:** CHANGE (proposto), TEST (planejado), DEFER (novas Skills canônicas).  
**Arquivos de origem inspecionados:** `DOCS GERAIS/SKILL (1).md` a `SKILL (7).md`; `DOCS GERAIS/ROOM_3_SKILL_ARCHITECTURE.md`; `DOCS GERAIS/ROOM_3_ROUND_B_SKILL_REVIEW.md`; `DOCS GERAIS/ROOM_3_TRANSVERSAL_RED_TEAM.md`; `DOCS GERAIS/ROOM_4_INFORMATION_SEARCH_COMMANDMENTS_SKILL.md`.  
**Arquivos-alvo previstos:** `skills/resolution_audit/SKILL.md`, `skills/question_diagnosis_routing/SKILL.md`, `skills/reference_class_base_rate/SKILL.md`, `skills/information_strategy_evidence/SKILL.md`, `skills/causal_model_rivals/SKILL.md`, `skills/probability_synthesis_qa/SKILL.md`, `skills/reforecast_learning/SKILL.md` e testes associados; nomes/caminhos devem ser reconciliados com a estrutura canônica antes de criar arquivos. **Estado observado:** somente Skills 6 e 7 constam hoje sob `skills/`; os sete drafts estão em `DOCS GERAIS/`.

#### Ficha R3-P1.1 — Skill 1: Resolution Audit
- **Antes → Depois proposto:** manter `ResolutionContract` e gate mínimo universal; explicitar bloqueio/escalada para ambiguidades materiais de evento, entidade, regra de qualificação, janela temporal, fonte de resolução, unidade e universo; registrar near misses e divergência entre fenômeno real e evento pontuado.
- **Por quê / impacto:** impede pesquisa e previsão sobre o alvo errado; handoff para Skill 2, Room 2 e, quando necessário, pedido focal ao Room 4.
- **Verificação pendente:** fixtures de bill/produto homônimo, publicação após cutoff, métrica/unidade divergente, evento real sem registro qualificado; confirmar que a ambiguidade impede submissão confiante, não que toda questão simples vira investigação longa.

#### Ficha R3-P1.2 — Skill 2: Question Diagnosis / Routing
- **Antes → Depois proposto:** preservar `ForecastRun.routing_state`; melhorar tags de formato/domínio/ambiente informacional, sinais de risco e recomendações de modo mínimo/normal/deep e condições de reclassificação; **não** atribuir à Skill orçamento, seleção de API ou execução.
- **Por quê / impacto:** permite que o Runtime/Cost Policy escolha recursos a partir de diagnóstico metodológico, sem duplicar a autoridade operacional.
- **Verificação pendente:** perguntas simples, registros quantitativos, geopolítica adversarial, dados com caudas e casos de escalada/de-escalada; garantir que o budget continua no Room 5.

#### Ficha R3-P1.3 — Skill 3: Reference Class / Base Rate
- **Antes → Depois proposto:** preservar `ReferenceClass` distinto de `BaseRate`; tornar explícitos denominador, população elegível, janela, critérios de inclusão/exclusão, seleção de comparáveis, viés de seleção, tamanho amostral, transportabilidade e quebras estruturais; preservar estado sem prior defensável.
- **Por quê / impacto:** evita taxas-base com população errada e analogias artificiais; usa dados históricos entregues pelo Room 4 sem converter notícias atuais em prior retroativo.
- **Verificação pendente:** denominador errado, classes alternativas, seleção enviesada, mudança de regime, série com definição alterada e ausência legítima de classe de referência.

#### Ficha R3-P1.4 — Skill 4: Information Strategy / Evidence
- **Antes → Depois proposto:** preservar a distinção entre objetivo epistemológico/evidência (`EvidenceCard`) e infraestrutura de pesquisa; tornar verificável `lacuna → pergunta de pesquisa → hipótese/rival ou alvo → observação discriminante → família de fontes → critério de parada → EvidenceCard`; reforçar dependência/common origin, contradição, timestamps e não conversão automática de força de evidência em pontos percentuais.
- **Por quê / impacto:** a Skill 4 define **o que e por que pesquisar** e interpreta evidências; Room 4A traduz isso em plano operacional, 4B busca, 4C valida e 4D entrega. Pode ser chamada iterativamente por Skills 1, 3, 5 e 7.
- **Verificação pendente:** busca sem lacuna, notícia prestigiosa não diagnóstica, três URLs da mesma origem, evidência adversa, série errada, parada por baixo valor marginal, retorno à Skill 5 quando rival muda.

#### Ficha R3-P1.5 — Skill 5: Causal Model / Rivals
- **Antes → Depois proposto:** explicitar vínculos verificáveis entre mecanismos, hipóteses rivais, condições necessárias, sinais, falsificadores, evidências existentes e pedidos direcionados à Skill 4; preservar `Hypothesis` ≠ `CausalModel` e não atribuir probabilidade final aqui.
- **Por quê / impacto:** evita narrativa única e pesquisas confirmatórias; conecta o modelo causal do Room 2 ao ciclo Skill 4 ↔ Room 4 ↔ Skill 5.
- **Verificação pendente:** dois mecanismos rivais com evidência discriminante, contraevidência, gargalo institucional, choque de regime, ausência de mecanismo comprovado.

#### Ficha R3-P1.6 — Skill 6: Probability Synthesis / QA
- **Antes → Depois proposto:** preservar `ProbabilityUpdate` e `ForecastOutput`; reforçar trilha de prior → evidência → posterior → forecast raw → ajustes opcionais → payload submetido, com unidades, denominadores, quantis, bins, PMF/CDF, tails, soma e readback de submissão quando suportado; calibração e ensemble permanecem condicionais a evidência experimental.
- **Por quê / impacto:** protege integridade entre raciocínio e previsão pontuada; parte dos invariantes e serialização pertencem ao Room 2/Runtime/adaptador, não devem ser implementados duplicadamente na Skill.
- **Verificação pendente:** percentuais vs probabilidades, quantis não monótonos, clipping, tails, diferença raw/final/submitted e retorno da API.

#### Ficha R3-P1.7 — Skill 7: Reforecast / Learning
- **Antes → Depois proposto:** manter nova `ForecastRun(t1)` ligada a `ForecastRun(t0)`, não criar objeto Reforecast; detalhar gatilhos materiais, atualização parcial, histórico de versões, cutoff informacional, pós-mortem e prevenção de hindsight/temporal leakage.
- **Por quê / impacto:** possibilita monitoramento eficiente e aprendizagem testável com Rooms 5–7 e memória posterior, sem rerodar tudo a cada notícia.
- **Verificação pendente:** sinal material vs duplicado, revisão parcial, clarificação de resolver, replay histórico sem vazamento e postmortem de previsão resolvida.

#### Ficha R3-P1.8 — Integração, especialização e congelamento
- **Antes → Depois proposto:** não criar oitava Skill canônica. Reconciliar os sete drafts com Skills 6–7 já existentes, instalar/atualizar Skills 1–5 somente após diff e aprovação; testar cadeia `1 → 2 → 3 → 5 → 4 → Room 4 → 5(revisita) → 6 → 7`, incluindo chamadas antecipadas/iterativas da Skill 4.
- **Especialização proposta:** manter Skill 4 como regra epistemológica geral e desenvolver **playbooks/subprocedimentos acionados por perfil e tipo de necessidade**, sem inflar o texto-base: Mantic registry/cohort/CSV/filter/quantitative reconstruction; macroeconomia séries oficiais e revisões; geopolítica Ásia atores, sinais, documentos primários e cronologias; outras famílias apenas após levantamento empírico. São competências de pesquisa reutilizáveis, **não** novas Skills canônicas.
- **Por quê / impacto:** pesquisa diferente conforme pergunta, com especialização controlada, reutilização e possibilidade de auditar escolhas; seleção de playbook/planejamento pertence sobretudo a Room 4A, execução de bases/CSV/filtros a 4B/4C, proveniência a 4D; a Skill 2 fornece tags de domínio e a Skill 5 necessidades discriminantes.
- **Levantamento Mantic obrigatório antes de fixar playbooks:** inventariar questões do torneio, domínio/subdomínio, bases efetivamente usadas, tipos de arquivos, filtros/IDs, população/denominadores, séries, versões, autoridade de resolução, consultas que funcionaram/falharam e frequência por fonte; separar uso observado de fonte apenas recomendada. Não declarar resultados desse levantamento antes de executá-lo.
- **Verificação pendente:** matriz de ownership, testes de handoff, 2–3 casos por família, falsos acionamentos de playbook, fallback quando fonte oficial não cobre o alvo, custos, temporal cutoff, auditoria transversal e aprovação para freeze.

**Rastreabilidade:** esta entrada registra **somente decisões/recomendações para implementação futura**; commit desta atualização do Book deve ser anotado após gravação.  
**Pendências:** responsável Room 3 revisar e aprovar; coordenar contrato Skill 4 ↔ Room 4A; Room 5 manter budget separado; registrar diffs, testes reais e commits em novas entradas ao implementar.  


### 2026-11-30 — R3-I1: Skills 1–3 revisadas e instaladas no diretório canônico

**Estado / versão:** REVISED DRAFT; documentação efetivamente alterada, **sem execução de testes de regressão ou validação end-to-end**; não frozen.  
**Tipo:** CHANGE / ADD / TEST (especificações somente).  
**Arquivos alterados:** `DOCS GERAIS/SKILL (1).md`, `DOCS GERAIS/SKILL (2).md`, `DOCS GERAIS/SKILL (3).md`.  
**Arquivos criados:** `skills/resolution_audit/SKILL.md`, `skills/question_diagnosis_routing/SKILL.md`, `skills/reference_class_base_rate/SKILL.md`. Cada arquivo canônico recebeu a íntegra do draft correspondente mais a seção de refinamento; não foi criada uma Skill 8.

**Antes → Depois:**
- **Skill 1:** checklist de equivalência de alvo e gate PASS / PASS_WITH_ASSUMPTION / ESCALATE / BLOCK; bloqueia ambiguidades materiais e divergências de evento/unidade/janela; evita bloqueio por trivialidade.
- **Skill 2:** rubric observável MINIMAL / STANDARD / DEEP, diagnóstico de operações de dados, sinais de escalada e de-escalada; mantém budget, APIs, providers e execução sob Room 5.
- **Skill 3:** auditoria explícita de numerador, denominador, população elegível, seleção de classes, vieses, compatibilidade, quebra estrutural, cutoff e ausência defensável de prior.

**Justificativa / impacto:** transformar recomendações da ficha R3-P1 em decisões auditáveis, com interfaces já previstas no Room 2, Room 4 e Room 5.  
**Verificação:** inspeção documental e commits de gravação; **nenhum teste automatizado executado nesta rodada**. Casos de regressão estão especificados nas três Skills para implementação posterior em Room 7.  
**Rastreabilidade — commits:** Skill 1 draft `d75c4b86`, canônica `112300b7`; Skill 2 draft `3d9ba99e`, canônica `be3246a9`; Skill 3 draft `7f5c1e89`, canônica `6021b4f8`.  
**Pendências:** executar casos adversariais e testes de schema/handoff; conectar gates ao Runtime/Room 5; revisar e congelar somente após evidência de funcionamento. **Skills 4–7 não alteradas nesta rodada**; Skill 4 reservada para designer/Room 4A.

---

## ROOM 4 — Information Engine (4A, 4B, 4C, 4D)

**2026-11-30 — Sem alteração nesta rodada.** A interface Room 1 → 4A foi esclarecida na documentação do Room 1. Implementação e especialização do Room 4 continuam tarefa própria.

---

## ROOM 5 — Runtime, Orchestration e Cost Policy

**2026-11-30 — Sem alteração direta nesta rodada.** O novo campo `ForecastRun.experimental_context` poderá ser preenchido por Runtime e experimentos, sujeito a implementação posterior.

---

## ROOM 6 — Observability / Evaluation Lab

**2026-11-30 — Sem alteração direta nesta rodada.** Instrumentação deverá conservar IDs, versões e experiment arms para permitir comparação entre versões e métodos.

---

## ROOM 7 — Test Harness, red teaming e experimentos

**2026-11-30 — Sem alteração direta nesta rodada.** Padrão experimental Propose → Probe → Compose encontra-se documentado em `GOOGLE_HARNESS_LESSONS.md` para consideração posterior.

---

## ROOM 8 — Memória / Integrações posteriores

**2026-11-30 — Sem alteração direta nesta rodada.** Evitar duplicar histórico de decisões em um banco de memória sem definir antes canonical source e regras de sincronização.

---

## Pendências imediatas desta revisão

1. Executar `python -m unittest discover -s tests -v` num checkout do repositório com `jsonschema` e `PyYAML`; registrar resultados no próximo entry de Room 2.
2. Executar suite `information_engine/tests` e verificar se contratos de Room 4A e Runtime continuam compatíveis.
3. Acrescentar integração efetiva dos invariantes de quantis, CDF, PMF, elegibilidade/unidades e round-trip no adaptador de submissão; criar fixtures adversariais.
4. Recuperar Skills locais 3–5 antes de qualquer reconstrução.
