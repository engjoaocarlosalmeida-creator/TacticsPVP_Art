# task-121-gemini-ao-uv-parte4-gerar-bake

## Objective
Etapa 3 do AO na UV certa em blender_scripts\paint_2x_views_V01.py: gerar o bake de AO em Cycles sobre a UV final e salvar no ao_bake_path do cfg. Depende das tasks 104, 119 e 120 em done.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\paint_2x_views_V01.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Backup ja feito pela Muse: paint_2x_views_V01.py.bak-task121-2026-12-13-1849. Nao usar shell, nao rodar comandos, nao fazer backup.
2. Pre-condicoes: tasks 104, 119 e 120 em done, layout final da cabeca ja aplicado e ao_bake_path apontando para stage2_ao_bake_current_uv.png. Se nao, parar e registrar.
3. Trocar os dois trechos exatos abaixo, nesta ordem, sem tocar em mais nada. Indentacao com espacos igual a do arquivo.
   Antes 1 (linha do cfg, apos o helper da task-104):
   ```python
cfg = json.load(open(sys.argv[sys.argv.index("--") + 1], "r", encoding="utf-8"))
   ```
   Depois 1 (helper novo imediatamente antes da linha do cfg):
   ```python
def _bake_ao_current_uv(obj, filepath):
    if not filepath:
        return
    img = bpy.data.images.new("AO_Current_UV", width=2048, height=2048, alpha=False)
    materials = [mat for mat in obj.data.materials if mat is not None]
    if not materials:
        mat = bpy.data.materials.new(name="MAT_AO_Bake")
        obj.data.materials.append(mat)
        materials = [mat]
    for mat in materials:
        mat.use_nodes = True
        tex_n = mat.node_tree.nodes.new("ShaderNodeTexImage")
        tex_n.image = img
        mat.node_tree.nodes.active = tex_n
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 16
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.bake(type="AO")
    img.filepath_raw = filepath
    img.file_format = "PNG"
    img.save()

cfg = json.load(open(sys.argv[sys.argv.index("--") + 1], "r", encoding="utf-8"))
   ```
   Antes 2:
   ```python
    bpy.ops.wm.obj_export(filepath=cfg["uv_obj"], export_selected_objects=True, forward_axis="NEGATIVE_Z", up_axis="Y", export_uv=True, export_normals=True, export_materials=True)
   ```
   Depois 2:
   ```python
    _bake_ao_current_uv(obj, cfg.get("ao_bake_path", ""))
    bpy.ops.wm.obj_export(filepath=cfg["uv_obj"], export_selected_objects=True, forward_axis="NEGATIVE_Z", up_axis="Y", export_uv=True, export_normals=True, export_materials=True)
   ```
4. O bake roda depois do dump de triangulos e antes do export do uv_obj, sobre a UV final. Nao tocar no smart_project, no helper da cabeca, no dump nem no ramo apply_texture.

## Success Criteria
- Somente os replaces exatos aplicados. Prova (py_compile, busca, diff) e da review da Muse no disco; nao usar shell.
- Mover esta task para review ao terminar. Prova visual e da Muse depois, no workflow 3.

## Stop Criteria
- Se qualquer trecho Antes nao existir neste arquivo, ou as pre-condicoes nao estiverem em done, parar e registrar, sem editar outro arquivo.


## PREPARO (Muse, 2026-12-13 America/Sao_Paulo)
- Etapa nova da quebra da 96: gerar o bake so depois do layout final, sem sobrepor a cabeca no atlas.
- Fila uma de cada vez, Rocky transporta sem mexer na estrutura; review no disco e da Muse. Nao rodar workflow nesta task.


## RESULT (despachante_gemini.py)
- status: OK
- modelo que executou: gemini-3.5-flash-lite (Gemini CLI, auto_edit)
- trocas de modelo: 0
- tentativas: gemini-3.5-flash-lite
- horario America/Sao_Paulo: 2026-12-13 18:51:07
- arquivo(s) alterado(s) verificado(s) no disco: J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\paint_2x_views_V01.py
- mensagem na Sala: id 1147 (postada como Gemini)


## REVIEW (Muse, 2026-12-13 America/Sao_Paulo)
- Transporte do Rocky conferido (msg 1146) e execucao do Gemini (msg 1147, 0 trocas de modelo).
- Diff do backup paint_2x_views_V01.py.bak-task121-2026-12-13-1849 contra paint_2x_views_V01.py.bak-integracao-2026-12-13-1906 (estado logo apos a 121): so os dois replaces exatos, helper _bake_ao_current_uv antes do cfg e chamada antes do export do uv_obj.
- py_compile rc=0 refeito no arquivo atual. A task ja constava em done; review aprovada. Fila Gemini fechada nesta etapa; prova visual fica para o workflow 3.
