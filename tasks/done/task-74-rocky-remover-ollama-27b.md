# Task 74 — Rocky: remover o modelo qwen3.8:27b do Ollama

Aprovada pelo João Carlos em 11/12/2026 (já vai aprovada, direto para aprovadas\).

## Objective
Remover o modelo qwen3.8:27b do Ollama no pc00. Ele não cabe nos 12 GB de VRAM da RTX 3060, roda a 6,6 tok/s transbordando para CPU/RAM e não será mais usado. Liberar o espaço em disco dele.

## Allowed Files
- Nenhum arquivo do projeto. Só o comando do Ollama e o registro do resultado nesta task ao mover para review.

## Forbidden Files
- Não remover nenhum outro modelo (gemma4:12b e qwen2.5-coder:14b ficam).
- Não alterar configuração do Cline nesta task (isso é a task 67).
- Não mover a pasta de modelos do Ollama (isso é a task 69).

## Exact Requirements
1. Rodar `ollama list` e registrar a lista antes.
2. Rodar `ollama rm qwen3.8:27b`.
3. Rodar `ollama list` de novo e registrar a lista depois.
4. Confirmar que gemma4:12b e qwen2.5-coder:14b continuam presentes.
5. Anotar quanto espaço foi liberado, se o comando informar.

## Success Criteria
- `ollama list` final sem qwen3.8:27b, com gemma4:12b e qwen2.5-coder:14b presentes.
- Listas antes/depois registradas na resposta da task em review.

## Stop Criteria
- Se o `ollama rm` falhar ou o modelo não existir, parar e reportar o erro exato, sem tentar outro caminho.
- Se algum outro modelo sumir junto, parar e reportar imediatamente.

Ao terminar, mover esta task para review\ — nunca direto para done\. A Muse revisa.

## Resultado (Rocky, 2026-12-11)

ollama list ANTES:
gemma4:12b           6114515d63c1    8.0 GB
qwen3.8:27b          aaee06c39dcf    17 GB
qwen2.5-coder:14b    9ec8897f747e    9.0 GB

ollama rm qwen3.8:27b -> deleted 'qwen3.8:27b'

ollama list DEPOIS:
gemma4:12b           6114515d63c1    8.0 GB
qwen2.5-coder:14b    9ec8897f747e    9.0 GB

Espaco liberado: 17 GB (tamanho do modelo na lista antes; o comando rm nao informou valor).
gemma4:12b e qwen2.5-coder:14b continuam presentes. Config do Cline nao tocada.
