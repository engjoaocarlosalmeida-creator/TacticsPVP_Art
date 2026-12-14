# task-104-gemini-cabeca-atlas-parte2-escalar

## Objective
Etapa 1 da cabeca no atlas em blender_scripts\paint_2x_views_V01.py: inserir _scale_head_uv_islands, que identifica ilhas UV por conectividade e escala 3,0x as ilhas com centro nos 18% superiores de Z. Nao depende da task 103; o ponto ja esta localizado.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\paint_2x_views_V01.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Backup ja feito pela Muse: paint_2x_views_V01.py.bak-task104-2026-12-13-1810. Nao usar shell, nao rodar comandos, nao fazer backup.
2. Inserir somente a funcao _scale_head_uv_islands antes da linha do cfg, substituindo o trecho exato abaixo. Indentacao com espacos igual a do arquivo. Nesta etapa a funcao ainda nao e chamada.
   Antes (trecho exato, uma unica ocorrencia):
   ```python
cfg = json.load(open(sys.argv[sys.argv.index("--") + 1], "r", encoding="utf-8"))
   ```
   Depois (substituir por este bloco inteiro):
   ```python
def _scale_head_uv_islands(obj, factor=3.0):
    me = obj.data
    uv_data = me.uv_layers.active.data
    pts = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    z_min = min(v.z for v in pts)
    z_max = max(v.z for v in pts)
    head_z = z_min + 0.82 * (z_max - z_min)
    parent = list(range(len(me.polygons)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra
    loop_owner = {}
    for poly in me.polygons:
        for li in poly.loop_indices:
            loop = me.loops[li]
            key = (loop.vertex_index, round(float(uv_data[li].uv.x), 6), round(float(uv_data[li].uv.y), 6))
            if key in loop_owner:
                union(poly.index, loop_owner[key])
            else:
                loop_owner[key] = poly.index
    islands = {}
    for poly in me.polygons:
        islands.setdefault(find(poly.index), []).append(poly)
    scaled = 0
    for polys in islands.values():
        center_z = sum(float((obj.matrix_world @ p.center).z) for p in polys) / len(polys)
        if center_z < head_z:
            continue
        loop_ids = sorted({li for p in polys for li in p.loop_indices})
        cx = sum(float(uv_data[li].uv.x) for li in loop_ids) / len(loop_ids)
        cy = sum(float(uv_data[li].uv.y) for li in loop_ids) / len(loop_ids)
        for li in loop_ids:
            uv_data[li].uv.x = cx + (float(uv_data[li].uv.x) - cx) * factor
            uv_data[li].uv.y = cy + (float(uv_data[li].uv.y) - cy) * factor
        scaled += 1
    return scaled

cfg = json.load(open(sys.argv[sys.argv.index("--") + 1], "r", encoding="utf-8"))
   ```
3. Nao tocar no smart_project, no dump de triangulos, no export nem em nenhum outro trecho. Chamar a funcao e empacotar e a task-119.

## Success Criteria
- Somente o replace exato aplicado. Prova (py_compile, busca, diff) e da review da Muse no disco; nao usar shell.
- Mover esta task para review ao terminar. Prova visual e da Muse depois, no workflow 3.

## Stop Criteria
- Se o trecho Antes nao existir neste arquivo, parar e registrar, sem editar outro arquivo.


## PREPARO (Muse, 2026-12-13 America/Sao_Paulo)
- Quebrada em duas etapas: esta insere so o helper; a task-119 chama e empacota.
- Task-103 cancelada por redundancia: exploracao fora do Gemini.
- Fila uma de cada vez, Rocky transporta sem mexer na estrutura; review no disco e da Muse. Nao rodar workflow nesta task.


## RESULT (despachante_gemini.py)
- status: OK
- modelo que executou: gemini-3.5-flash-lite (Gemini CLI, auto_edit)
- trocas de modelo: 2
- tentativas: gemini-3.5-flash-lite -> gemini-3.1-flash-lite -> gemini-3.5-flash-lite
- horario America/Sao_Paulo: 2026-12-13 18:14:22
- arquivo(s) alterado(s) verificado(s) no disco: J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\paint_2x_views_V01.py
- mensagem na Sala: id 1122 (postada como Gemini)
