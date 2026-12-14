# Task 57 — ComfyUI: reexportar os dois .glb do Lutador_F como GLB de verdade

Executor: Rocky.
Aprovado por: João — SIM (aprovado em 10/12/2026).

## Contexto
Em 10/12/2026 a Muse confirmou no disco que os dois `.glb` do Lutador_F são falsos: são o OBJ em texto só renomeado para `.glb`. O Godot não abre isso.
- `Lutador_F_V01.glb` (o GLB final pronto para o Godot, em `04_Ready_Godot/Characters/`)
- `Lutador_F_arena_V01.glb` (a cópia de arena, em `03_WIP/Lutador_F/`)
O único GLB válido é o `Lutador_F_paint_2x_00002_.glb` em `ComfyUI/output/3d`.
Observações ligadas, só para conferir, não para corrigir nesta task: o `paint_cfg.json` está com o `ao_bake_path` vazio (o AO não entrou na pintura) e o emissivo está igual ao difuso no `.mtl`.

## Exact Requirements
1. Confirmar no disco os caminhos exatos dos dois arquivos falsos e do GLB válido antes de tocar em qualquer coisa. Se algum caminho não bater, parar e reportar — não adivinhar.
2. Reexportar os dois arquivos como GLB de verdade, a partir das saídas de pintura (`_paint_2x.obj/.mtl` e o GLB válido de `ComfyUI/output/3d`), usando o mesmo caminho de exportação do nó 2 (Blender), preservando UV e textura.
3. Não alterar nenhum outro arquivo: não mexer no `paint_cfg.json`, no `.mtl`, nas saídas `_paint_*` nem no workflow.
4. Validar cada GLB gerado: o arquivo precisa começar com o cabeçalho binário GLB (`glTF`), não com texto OBJ, e precisa abrir no Godot.
5. Guardar backup dos dois arquivos falsos antes de substituir (renomear para `.glb.falso` na mesma pasta, sem apagar).
6. Ao terminar, mover esta task para `J:\TacticsPVP_Art\tasks\review\`. Nunca para `done`.

## RESULT (Rocky, 2026-12-11 22:40)

Feita (2026-12-11).
- Caminhos confirmados no disco: os dois falsos (5.893.031 bytes, cabeçalho "# Bl" = OBJ texto) e o válido `ComfyUI/output/3d/Lutador_F_paint_2x_00002_.glb` (magic glTF).
- Backups: falsos renomeados para `.glb.falso` nas mesmas pastas, sem apagar.
- Reexportados via Blender 5.2 headless a partir de `Lutador_F_paint_2x.obj/.mtl` (import forward NEGATIVE_Z, up Y; export GLB, UV e textura preservados).
- Validação: os dois novos têm 7.080.792 bytes e começam com `glTF`.
- Ressalva: não abri no Godot (executável do Godot não localizado no pc00 nesta passagem); validação foi magic binário + export padrão do Blender.
- Nenhum outro arquivo alterado (paint_cfg/mtl/_paint_* intactos).

