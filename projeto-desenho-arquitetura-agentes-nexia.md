# Projeto — Desenho de Arquitetura de Agentes NexIA

Base de estudo enviada pelo João em 2026-12-31: vídeo sobre sistemas multiagentes usando back office de hospital como exemplo. Projeto original NexIA, sem copiar conteúdo: aproveitar os problemas de desenho e aplicar aos casos do João.

## Pergunta central
Quando um agente vira vários agentes, e quando vários agentes viram só bagunça cara?

## Regra de divisão
Só separar agente quando houver pelo menos um destes motivos:
1. Permissão diferente: quem lê documento externo não aperta enviar.
2. Contexto diferente: cada especialista carrega só o que precisa.
3. Risco diferente: ação irreversível fica isolada com gate.
4. Custo diferente: modelo barato classifica, modelo forte decide.
5. Prova diferente: verificador com contexto limpo julga sem ter produzido.

Sem motivo, é função comum, não agente.

## Arquitetura padrão NexIA
- Entrada: canal, identidade, consentimento e classificação de risco.
- Supervisor: quebra a meta em grafo com condição de pronto.
- Especialistas: um por chunk, ferramenta classificada só lê / desfaz / não desfaz.
- Estado compartilhado: muitos leitores, um escritor por vez, fonte e data em cada fato.
- Handoff verificável: mensagem com entrada, saída esperada, limite e critério de aceite.
- Fila e idempotência: repetir sem duplicar envio, cobrança ou agendamento.
- Verificador independente: evidência antes de pronto, evals e casos de borda.
- Gate humano: publicar, gastar, preço, mensagem externa, dado pessoal e irreversível.
- Observabilidade: log de decisão, custo por tarefa, latência, erro e rollback.

## Padrões de comunicação
- Pipeline: etapa termina, próxima começa. Bom para processo linear.
- Supervisor: coordena especialistas. Bom para meta com várias frentes.
- Handoff: passa bastão com contrato. Bom quando muda dono e permissão.
- Quadro compartilhado: estado visível para todos. Bom com um escritor por vez.
- Eventos: reage ao que aconteceu. Bom para monitor e alerta.
- Debate: só quando decisão cara merece confronto com verificador.

## Casos do João para treinar
1. Axion WhatsApp: leitor, classificador, rascunho, gate, envio idempotente.
2. Contrata Mais: coletor, classificador, correlator, verificador, gate de contato.
3. RTC Hub: leitura normativa, desenho, verificador, gate legal e humano.
4. AGF: dado financeiro sem dado real até RLS, backup e rate limit.
5. Guia Compra Certa: minerador, redator, verificador de link, gate de publicação.

## Entregáveis do projeto
1. Mapa de uma página por caso: agentes, ferramentas, risco, estado e gate.
2. Checklist de divisão: agente ou função?
3. Contrato de handoff reutilizável.
4. Evals mínimos: duplicidade, dado faltante, prompt injection, queda no meio, custo estourado.
5. Aula curta para o João com recall ativo, pela metodologia dele.

## Critério de pronto
Nenhum desenho é pronto sem: menor versão segura, permissão mínima, fonte da verdade, prova sem confiar no modelo, repetição sem duplicar, custo por tarefa e rollback nomeado.
