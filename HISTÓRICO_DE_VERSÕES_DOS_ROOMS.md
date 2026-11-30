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
