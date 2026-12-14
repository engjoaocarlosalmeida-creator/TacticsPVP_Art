# task-64-rocky-paint-stage4-tratar-255-sem-grupo

**Executor:** Rocky
**Aprovado por:** João — SIM (aprovado em 10/12/2026, como parte do plano de correção P1–P5 / AO / emissivo)
**Status:** na fila — aguardando o Rocky

## Objetivo

Fazer a etapa 4 tratar explicitamente os pixels sem grupo material (valor 255), para que nenhum pixel da silhueta fique sem material definido na projeção.

## Contexto

A etapa 3 grava os mapas semânticos com grupos 0–3 e o valor 255 para "sem grupo". Na corrida do Lutador_F em 10/12/2026, cerca de 2% da silhueta ficou com 255: 8.230 px na frente (1,78%) e 9.700 px no verso (2,12%). A etapa 4 não trata o 255 explicitamente — esses pixels ficam sem material. Problema P4 da análise da etapa 3 em 10/12/2026.

## Arquivo permitido (somente este arquivo)

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage4_project.py`

Não edite nenhum outro arquivo. Não edite o workflow JSON, o arquivo do nó, nem nenhum script do Blender.

## Requisitos

1. No `stage4_project.py`, encontre onde os grupos do mapa semântico são lidos e projetados.
2. Trate o valor 255 explicitamente: atribua cada pixel 255 ao grupo material vizinho mais próximo (por maioria dos vizinhos) ou, se não houver vizinho válido, ao grupo padrão definido pelo pipeline. Não deixe nenhum pixel 255 sem grupo ao final da projeção.
3. Não mude os grupos 0–3, não mude a geometria, os UVs, nem os nomes dos arquivos de saída.
4. Não mude o comportamento para pixels que já têm grupo (0–3) — só o 255 é tratado.

## Validação

- Rode `py_compile` somente no arquivo editado. Tem que passar com rc=0.
- NÃO rode Blender, ComfyUI, ou o workflow. NÃO rode diagnósticos da IDE.

## Regras

- Uma task, um arquivo, um erro. Não invente nem diagnostique mais nada.
- Ancore no texto exato do código, não em números de linha. Se um trecho não for encontrado, procure; se for diferente, PARE e reporte a diferença — não adivinhe.
- Se este arquivo não ler os grupos do mapa semântico nem fizer a projeção, PARE e reporte — não edite nada, e não vá editar outro arquivo.
- Quando terminar, mova esta task para `review\`. Nunca mova direto para `done\`.

## RESULT (Rocky, 2026-12-11 22:43)

Feita (2026-12-11). Só `stage4_project.py` editado; backup `stage4_project.py.bak-pre-task64`.
- Nova `_fill_sem_255()`: pixel 255 recebe o grupo válido (0–3) mais próximo via `cv2.distanceTransformWithLabels`; mapa todo 255 cai no grupo padrão 0. Grupos 0–3, geometria, UVs e nomes de saída intactos.
- Aplicada na leitura do `sem_maps.npz` em `project_views`, antes da projeção — nenhum 255 chega à projeção.
- Teste isolado no venv do pc00: [[0,0,255,2],[0,255,255,2],[3,3,255,255]] -> [[0,0,0,2],[0,0,2,2],[3,3,3,2]]; tudo-255 -> 0; sem 255 -> inalterado.
- `py_compile` rc=0 (venv do projeto). Não rodei Blender/ComfyUI/workflow.

