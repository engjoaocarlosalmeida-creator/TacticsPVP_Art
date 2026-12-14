# task-63-rocky-paint-stage3-metadados-proveniencia

**Executor:** Rocky
**Aprovado por:** João — SIM (aprovado em 10/12/2026, como parte do plano de correção P1–P5 / AO / emissivo)
**Status:** na fila — aguardando o Rocky

## Objetivo

Gravar metadados de proveniência nos arquivos da etapa 3 (o `sem_maps.npz` e os PNGs de parsing), para que qualquer arquivo carregue de onde veio, de qual etapa, e o que contém.

## Contexto

A etapa 3 (parsing semântico, SegFormer) grava arquivos sem nenhum metadado de proveniência. Os PNGs saem com `info` vazio e o `sem_maps.npz` só tem as chaves `front` e `back`, sem registrar que só existem frente e verso, nem de qual etapa, workflow ou data vieram. Problema P3 da análise da etapa 3 em 10/12/2026.

## Arquivo permitido (somente este arquivo)

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage3_parsing.py`

Não edite nenhum outro arquivo. Não edite o workflow JSON, o arquivo do nó, nem nenhum script do Blender. Não edite nenhum PNG ou NPZ no disco à mão.

## Requisitos

1. No `stage3_parsing.py`, ao gravar o `sem_maps.npz`, inclua uma chave de proveniência (por exemplo, `provenance`) com: o nome da etapa (`stage3_parsing`), o workflow (`workflow 03`), a data da execução e a lista de chaves presentes (`front`, `back`). Não mude o conteúdo nem o dtype de `front` e `back`.
2. Ao gravar os PNGs de parsing (`stage3_01_front_parsing.png` e `stage3_02_back_parsing.png` — ou os nomes que a task-59 definir), grave metadados de texto no PNG (PngInfo) com: etapa, workflow, data e o lado (front/back). Não mude o conteúdo, o tamanho nem o formato das imagens.
3. Não mude os nomes dos arquivos, as pastas de saída, nem nada além dos metadados.
4. Não mexa no OBJ nem em nenhuma outra etapa.

## Validação

- Rode `py_compile` somente no arquivo editado. Tem que passar com rc=0.
- NÃO rode Blender, ComfyUI ou o workflow. NÃO rode diagnósticos da IDE.

## Regras

- Uma task, um arquivo, um erro. Não invente nem diagnostique mais nada.
- Ancore no texto exato do código, não em números de linha. Se um trecho não for encontrado, procure; se for diferente, PARE e reporte a diferença — não adivinhe.
- Se este arquivo não gravar o `sem_maps.npz` nem os PNGs de parsing, PARE e reporte — não edite nada, e não vá editar outro arquivo.
- Quando terminar, mova esta task para `review\`. Nunca mova direto para `done\`.

## RESULT (Rocky, 2026-12-11 22:41)

Feita (2026-12-11). Só `stage3_parsing.py` editado; backup `stage3_parsing.py.bak-pre-task63`.
- `sem_maps.npz`: nova chave `provenance` (JSON: stage=stage3_parsing, workflow=workflow 03, data ISO, keys presentes). `front`/`back` sem mudança de conteúdo/dtype.
- PNGs `stage3_NN_<lado>_parsing.png`: PngInfo com stage, workflow, date e side. Imagem/tamanho/formato inalterados.
- Nomes, pastas e demais etapas intactos. Não rodei Blender/ComfyUI/workflow.
- `py_compile` rc=0 (venv do projeto no pc00).

