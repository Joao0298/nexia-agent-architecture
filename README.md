# NexIA Agent Architecture

Desenho de sistemas completos de agentes em produção, com segurança, gate humano e prova antes de chamar de pronto.

Por João Nunes, NexIA Conecta. Transformo processos manuais em agentes de IA com controle humano, registro e evidência.

## O problema

Agente em produção não falha só no prompt. Falha na peça que ninguém desenha: permissão, estado, duplicidade, custo, falha no meio do caminho e ação irreversível sem gate.

## A regra

Só separar um agente quando mudar pelo menos uma destas coisas:

- permissão: quem lê documento externo não aperta enviar
- contexto: cada especialista carrega só o que precisa
- risco: ação que não desfaz fica isolada
- custo: modelo barato classifica, modelo forte decide
- prova: verificador com contexto limpo julga sem ter produzido

Sem motivo, é função comum, não agente.

## Arquitetura

```text
entrada com identidade e risco
  -> supervisor com grafo e condição de pronto
  -> especialistas por chunk
  -> estado compartilhado: muitos leitores, um escritor
  -> handoff verificável
  -> fila e idempotência
  -> verificador independente
  -> gate humano
  -> observabilidade e custo por tarefa
```

Ferramenta por classe de risco:

| Classe | Exemplo | Regra |
|---|---|---|
| só lê | ler mensagem, consultar base | roda sozinho |
| desfaz | salvar rascunho, criar tarefa | roda com log |
| não desfaz | enviar, cobrar, apagar, publicar | só com gate humano |

## Cases de estudo

Sete exemplos executáveis, sem API e sem dado real, em `exemplos-7-videos/`:

1. **Back office multiagente** — leitor que nunca envia, gate e idempotência bloqueando duplicado.
2. **Trace de falha** — log por etapa para achar o bug invisível.
3. **Harness de avaliação** — casos dourados medindo o agente antes de produção.
4. **Ferramenta por risco** — enviar pede gate, ler roda livre com log.
5. **Confiabilidade** — retry limitado com estado, sem loop infinito.
6. **Recuperação com fonte** — busca por relevância devolvendo a fonte, não palpite.
7. **Fila em tempo real** — prioridade para o urgente passar na frente.

Exemplo completo em `exemplo-local/`: leitor, classificador, redator, verificador independente, gate humano e envio idempotente.

## Rodar

```bash
cd exemplos-7-videos
python3 exemplos.py
python3 -m unittest -v

cd ../exemplo-local
python3 src/agents.py
python3 -m unittest discover -s tests -v
```

## Critério de pronto

Nenhum desenho é pronto sem:

- menor versão segura que já entrega valor
- permissão mínima por agente
- fonte da verdade nomeada
- prova sem confiar na palavra do modelo
- repetição sem duplicar efeito
- custo por tarefa e quem paga a infraestrutura
- rollback nomeado antes de ir para produção

## Método

Chunk por vez, caso real primeiro, recall ativo, erro vira checklist, revisão espaçada. Aprender desenhando, quebrando, testando e corrigindo.
