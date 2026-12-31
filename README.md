# Arquitetura de Agentes NexIA — projeto de estudo e exemplo prático

Projeto original de João Nunes / NexIA Conecta para aprender desenho de sistemas completos de agentes em produção com segurança, pela metodologia Learning to Learn dele: chunk, caso real, recall ativo, erro vira checklist, revisão espaçada.

## Canal estudado
Soheib Kiani (@soheibkiani), 7 vídeos públicos conferidos em 2026-12-31:
1. Multi-Agent Systems Explained: How I'd Build an AI Hospital — 27:05
2. When AI Fails: How to Trace and Fix the Invisible Bugs — 25:52
3. Harness Engineering Full Course: Build Better AI Systems — 26:43
4. How I Build AI Agents: A Complete Architecture Guide — 33:17
5. The Secret to Reliable AI Agents: System Design Principles — 20:30
6. Every RAG Technique Explained Visually — 46:02
7. System Design Masterclass: Uber's Real-Time Architecture — 39:05

Resumo do canal: arquitetura de agentes, harness, confiabilidade, RAG e system design, sempre com desenho visual e problema prático. Usar como mapa de estudo, sem copiar conteúdo.

## Referências GitHub pesquisadas
- OpenStriker: harness multiagente verification-first, Python sem dependências, gates bloqueantes.
- ai-runtime-lab: fases executáveis de FSM, retry/idempotência, handoff, observabilidade e evals.
- Galeata issue: handoff tipado entre agentes com evidência, dedup e permissão por papel.
Referências são padrão de desenho; nenhum código copiado.

## Exemplo prático local
`exemplo-local/` roda sem API e sem dado real: leitor de documento externo que nunca envia, classificador, redator, verificador independente, gate humano e envio idempotente.

Rodar:
```bash
cd exemplo-local
python3 src/agents.py
python3 -m unittest discover -s tests -v
```

Evidência local em 2026-12-31: execução OK, segundo envio bloqueado por duplicidade, 2 testes passando.

## Arquitetura
Entrada com identidade e risco → supervisor com grafo e condição de pronto → especialistas por chunk → estado com muitos leitores e um escritor → handoff verificável → fila e idempotência → verificador independente → gate humano → observabilidade e custo por tarefa.

Regra de divisão: só separar agente quando mudar permissão, contexto, risco, custo ou prova. Sem motivo, é função comum.

## Publicação
Subir para GitHub só após gate do João em nome do repositório, público ou privado e licença. Antes de publicar: varredura de segredo, dado pessoal, cidade/família e prompt interno.
