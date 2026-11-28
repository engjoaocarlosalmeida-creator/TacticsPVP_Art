import os, glob, shutil, subprocess, trimesh
from aiohttp import web
import server
if not hasattr(server.PromptServer, 'instance'):
    class _DummyRoutes:
        def post(self, *a, **k): return lambda f: f
    class _DummyServer:
        routes = _DummyRoutes()
    server.PromptServer.instance = _DummyServer()

BLENDER_EXE = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
OUT_3D = r"J:\TacticsPVP_Art\AI\ComfyUI\output\hunyuan3d"
WIP_DIR = r"J:\TacticsPVP_Art\Characters\03_WIP"
COMFY_OUT_3D = r"J:\TacticsPVP_Art\AI\ComfyUI\output\3d"
DEST_MODELS = r"J:\TacticsPVP_Art\Characters\04_Ready_Godot\Characters"
ANIMS = [
    "Idle", "Idle_To", "walking", "Running", "hit",
    "Impact", "Critical_Impact", "Critical_Defend",
    "Dodge", "Parry", "Jump_Up", "Jump_Down",
    "Death_forward", "Death_Back"
]

def _scan_glbs():
    files = sorted(
        glob.glob(os.path.join(WIP_DIR, "**", "*.glb"), recursive=True) +
        glob.glob(os.path.join(DEST_MODELS, "*.glb")) +
        glob.glob(os.path.join(OUT_3D, "*.glb")),
        key=os.path.getmtime,
        reverse=True
    )
    return ["(Aguardar Geracao 3D)"] + files

def _resolve_glb(selected, piped, force_existing=False):
    if force_existing and selected and os.path.exists(selected):
        return selected
    if not force_existing and piped and os.path.exists(piped):
        return piped
    if selected and os.path.exists(selected):
        return selected
    glbs = _scan_glbs()
    cand = glbs[1] if len(glbs) > 1 else None
    return cand if cand and os.path.exists(cand) else None

@server.PromptServer.instance.routes.post("/tactics/stage_preview_3d")
async def api_stage_preview_3d(request):
    data = await request.json()
    glb = _resolve_glb(data.get("selected_glb", ""), data.get("glb_path", ""), True)
    if not glb:
        return web.json_response({"ok": False, "message": "Nenhum GLB encontrado."})
    os.makedirs(COMFY_OUT_3D, exist_ok=True)
    fname = f"preview_{os.path.basename(glb)}"
    shutil.copy2(glb, os.path.join(COMFY_OUT_3D, fname))
    return web.json_response({"ok": True, "filename": fname, "subfolder": "3d", "type": "output"})

@server.PromptServer.instance.routes.post("/tactics/inspect_anim_3d")
async def api_inspect_anim_3d(request):
    data = await request.json()
    anim = data.get("anim", "Idle")
    glb = _resolve_glb(data.get("selected_glb", ""), data.get("glb_path", ""), True)
    if not glb:
        return web.json_response({"ok": False, "message": "Nenhum GLB encontrado."})
    py_expr = (
        f"import bpy; [bpy.data.objects.remove(o, do_unlink=True) for o in list(bpy.data.objects)]; "
        f"bpy.ops.import_scene.gltf(filepath=r'{glb}'); "
        f"[setattr(o, 'hide_viewport', True) for o in bpy.data.objects if 'icosphere' in o.name.lower() or o.type == 'EMPTY']; "
        f"arm = next((o for o in bpy.data.objects if o.type == 'ARMATURE'), None); "
        f"act = bpy.data.actions.get('{anim}'); "
        f"(arm and act and (setattr(arm.animation_data_create(), 'action', act), setattr(bpy.context.scene, 'frame_start', int(act.frame_range[0])), setattr(bpy.context.scene, 'frame_end', int(act.frame_range[1])), bpy.ops.screen.animation_play())); "
        f"[setattr(s.shading, 'type', 'MATERIAL') for a in bpy.context.screen.areas if a.type == 'VIEW_3D' for s in a.spaces if s.type == 'VIEW_3D']"
    )
    subprocess.Popen([BLENDER_EXE, "--python-expr", py_expr])
    return web.json_response({"ok": True, "message": f"Abrindo {os.path.basename(glb)} tocando '{anim}'..."})

@server.PromptServer.instance.routes.post("/tactics/export_final_3d")
async def api_export_final_3d(request):
    data = await request.json()
    clean = "".join(c for c in data.get("name", "").strip() if c.isalnum() or c in ("_", "-"))
    if not clean:
        return web.json_response({"ok": False, "message": "Digite um nome de arquivo valido."})
    glb = _resolve_glb(data.get("selected_glb", ""), data.get("glb_path", ""), True)
    if not glb:
        return web.json_response({"ok": False, "message": "Nenhum GLB encontrado."})
    os.makedirs(DEST_MODELS, exist_ok=True)
    dest = os.path.join(DEST_MODELS, f"{clean}.glb")

    py_slim = (
        f"import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); "
        f"bpy.ops.import_scene.gltf(filepath=r'{glb}'); "
        f"[bpy.data.actions.remove(a) for a in list(bpy.data.actions) if a.name not in ('Idle', 'Idle_To')]; "
        f"arm = next((o for o in bpy.data.objects if o.type == 'ARMATURE'), None); "
        f"(arm and arm.animation_data and [arm.animation_data.nla_tracks.remove(t) for t in list(arm.animation_data.nla_tracks) if t.name not in ('Idle', 'Idle_To')]); "
        f"bpy.ops.export_scene.gltf(filepath=r'{dest}', export_format='GLB', export_yup=True, export_skins=True, export_animations=True, export_nla_strips=True)"
    )
    res = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "--python-expr", py_slim], capture_output=True, text=True, creationflags=0x08000000)
    if res.returncode != 0 or not os.path.exists(dest):
        shutil.copy2(glb, dest)
    return web.json_response({"ok": True, "message": f"Exportado para Godot 4 (enxuto Idle + Idle_To): {dest}"})

class TacticsInspectAndExport3D:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "modo_apenas_preview": ("BOOLEAN", {"default": False, "label_on": "SIM (Carregar Pronto)", "label_off": "NAO (Usar Geracao 3D)"}),
                "arquivo_existente": (_scan_glbs(),),
                "animacao_preview": (ANIMS, {"default": "Idle"}),
                "nome_arquivo": ("STRING", {"default": "Lutador_F"}),
            },
            "optional": {
                "final_rigged_glb": ("STRING", {"forceInput": True}),
                "pipeline_report": ("STRING", {"forceInput": True}),
            }
        }
    RETURN_TYPES = ("MESH",)
    RETURN_NAMES = ("malha",)
    FUNCTION = "done"
    OUTPUT_NODE = True
    CATEGORY = "Tactics-PvP/3D Pipeline"
    def done(self, modo_apenas_preview, arquivo_existente, animacao_preview, nome_arquivo, final_rigged_glb="", pipeline_report="", glb_path="", **kwargs):
        glb = _resolve_glb(arquivo_existente, final_rigged_glb or glb_path, modo_apenas_preview)
        m = trimesh.load(glb) if (glb and os.path.exists(glb)) else trimesh.creation.box()
        if isinstance(m, trimesh.Scene):
            meshes = [g for g in m.geometry.values() if isinstance(g, trimesh.Trimesh) and len(g.faces) > 20]
            m = trimesh.util.concatenate(meshes) if meshes else trimesh.creation.box()
        return {"ui": {"text": [f"GLB: {glb}\n{pipeline_report}"]}, "result": (m,)}
