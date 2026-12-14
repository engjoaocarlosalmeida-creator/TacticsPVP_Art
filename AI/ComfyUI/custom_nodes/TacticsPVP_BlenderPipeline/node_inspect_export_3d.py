import os, glob, shutil, subprocess, logging, trimesh, torch
import numpy as np
from PIL import Image
try:
    from comfy_api.latest._util.geometry_types import MESH
except Exception:
    MESH = object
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
        glob.glob(os.path.join(WIP_DIR, "**", "*.obj"), recursive=True) +
        glob.glob(os.path.join(DEST_MODELS, "*.glb")) +
        glob.glob(os.path.join(OUT_3D, "*.glb")) +
        glob.glob(os.path.join(OUT_3D, "*.obj")),
        key=os.path.getmtime,
        reverse=True
    )
    return ["(Aguardar Geracao 3D)"] + files

def _is_real_glb(path):
    # GLB de verdade: extensao .glb E magic bytes "glTF". OBJ renomeado nao passa.
    if not path or not str(path).lower().endswith(".glb") or not os.path.exists(path):
        return False
    try:
        with open(path, "rb") as f:
            return f.read(4) == b"glTF"
    except OSError:
        return False

def _resolve_glb(selected, piped, force_existing=False, require_real_glb=False):
    def ok(path):
        return _is_real_glb(path) if require_real_glb else bool(path and os.path.exists(path))
    if force_existing and ok(selected):
        return selected
    if not force_existing and ok(piped):
        return piped
    if ok(selected):
        return selected
    glbs = _scan_glbs()
    for cand in glbs[1:]:
        if ok(cand):
            return cand
    return None

def _remove_old_export(path):
    if not os.path.exists(path):
        return None
    try:
        os.remove(path)
        return None
    except OSError as exc:
        message = f"Nao foi possivel remover o arquivo antigo '{path}': {exc}"
        logging.error(message)
        return message

@server.PromptServer.instance.routes.post("/tactics/stage_preview_3d")
async def api_stage_preview_3d(request):
    data = await request.json()
    glb = _resolve_glb(data.get("selected_glb", ""), data.get("glb_path", ""), True)
    if not glb:
        return web.json_response({"ok": False, "message": "Nenhum arquivo 3D (.glb/.obj) encontrado."})
    os.makedirs(COMFY_OUT_3D, exist_ok=True)
    if glb.lower().endswith(".obj"):
        stem = os.path.splitext(os.path.basename(glb))[0]
        fname = f"preview_{stem}.glb"
        dst_glb = os.path.join(COMFY_OUT_3D, fname)
        scene_or_mesh = trimesh.load(glb)
        scene_or_mesh.export(dst_glb)
    else:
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
    glb = _resolve_glb(data.get("selected_glb", ""), data.get("glb_path", ""), True, require_real_glb=True)
    if not glb:
        return web.json_response({"ok": False, "message": "Nenhum GLB valido encontrado (arquivo .glb com cabecalho glTF). OBJ nao e GLB."})
    os.makedirs(DEST_MODELS, exist_ok=True)
    dest = os.path.join(DEST_MODELS, f"{clean}_V01.glb")

    arena_dir = os.path.join(WIP_DIR, clean)
    os.makedirs(arena_dir, exist_ok=True)
    arena_dest = os.path.join(arena_dir, f"{clean}_arena_V01.glb")
    remove_error = _remove_old_export(dest)
    if remove_error:
        return web.json_response({"ok": False, "message": "Export falhou: " + remove_error})
    remove_error = _remove_old_export(arena_dest)
    if remove_error:
        return web.json_response({"ok": False, "message": "Export falhou: " + remove_error})
    try:
        shutil.copy2(glb, arena_dest)
    except OSError as exc:
        detail = f"Falha ao gravar arquivo Arena '{arena_dest}': {exc}"
        logging.error(detail)
        return web.json_response({"ok": False, "message": detail})

    py_slim = (
        f"import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); "
        f"bpy.ops.import_scene.gltf(filepath=r'{glb}'); "
        f"[bpy.data.actions.remove(a) for a in list(bpy.data.actions) if a.name not in ('Idle', 'Idle_To')]; "
        f"arm = next((o for o in bpy.data.objects if o.type == 'ARMATURE'), None); "
        f"(arm and arm.animation_data and [arm.animation_data.nla_tracks.remove(t) for t in list(arm.animation_data.nla_tracks) if t.name not in ('Idle', 'Idle_To')]); "
        f"bpy.ops.export_scene.gltf(filepath=r'{dest}', export_format='GLB', export_yup=True, export_skins=True, export_animations=True, export_nla_strips=True)"
    )
    try:
        res = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "--python-expr", py_slim], capture_output=True, text=True, creationflags=0x08000000)
    except OSError as exc:
        detail = f"Falha ao iniciar o Blender para gravar '{dest}': {exc}"
        logging.error(detail)
        return web.json_response({"ok": False, "message": detail})
    if res.returncode != 0 or not _is_real_glb(dest):
        tail = (res.stderr or res.stdout or "").strip()[-500:]
        cleanup_error = _remove_old_export(dest)
        detail = "Export falhou no Blender (nenhum arquivo copiado como fallback): " + tail
        if cleanup_error:
            detail += "; " + cleanup_error
        logging.error(detail)
        return web.json_response({"ok": False, "message": detail})
    return web.json_response({"ok": True, "message": f"Exportado para Godot 4 (enxuto Idle + Idle_To): {dest} | Arena GLB arquivado em: {arena_dest}"})

ALLOWED_FOLDERS = {
    1: r"J:\TacticsPVP_Art\AI\ComfyUI\user\default\workflows",
    2: r"J:\TacticsPVP_Art\AI\ComfyUI\models\diffusion_models",
    3: r"J:\TacticsPVP_Art\AI\ComfyUI\models\text_encoders",
    4: r"J:\TacticsPVP_Art\AI\ComfyUI\models\vae",
    5: r"J:\TacticsPVP_Art\AI\ComfyUI\models\model_patches",
    6: r"J:\TacticsPVP_Art\AI\ComfyUI\input",
    7: r"J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline",
    8: r"J:\TacticsPVP_Art\Characters\03_WIP",
    9: r"J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\ComfyUI-Hunyuan3D-2.1",
    10: r"J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\ComfyUI-Hunyuan3D-2.1\hy3dshape\hy3dshape",
    11: r"J:\TacticsPVP_Art\AI\hy3dgen_cache\tencent\Hunyuan3D-2mv\hunyuan3d-dit-v2-mv",
    12: r"J:\TacticsPVP_Art\AI\hy3dgen_cache\tencent\Hunyuan3D-2.1",
    13: r"J:\TacticsPVP_Art\AI\ComfyUI\output\hunyuan3d",
    14: r"J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts",
    15: r"J:\TacticsPVP_Art\Characters\02_Master_Rigs",
    16: r"J:\TacticsPVP_Art\Characters\04_Ready_Godot\Characters",
}

def _cors_json(payload, status=200):
    return web.json_response(payload, status=status, headers={
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type",
    })

@server.PromptServer.instance.routes.route("*", "/tactics/open_folder")
async def api_open_folder(request):
    if request.method == "OPTIONS":
        return _cors_json({"ok": True})
    try:
        if request.method == "GET":
            fid = int(request.query.get("id", 0))
        else:
            data = await request.json()
            fid = int(data.get("folder_id", 0))
    except Exception:
        return _cors_json({"ok": False, "message": "ID invalido."}, status=400)
    folder = ALLOWED_FOLDERS.get(fid)
    if not folder:
        return _cors_json({"ok": False, "message": "Pasta nao autorizada."}, status=403)
    os.makedirs(folder, exist_ok=True)
    if not os.path.isdir(folder):
        return _cors_json({"ok": False, "message": "Diretorio inexistente."}, status=404)
    os.startfile(os.path.normpath(folder))
    return _cors_json({"ok": True, "folder": folder})

@server.PromptServer.instance.routes.get("/tactics/painel")
async def api_serve_panel(request):
    panel_path = r"J:\TacticsPVP_Art\PIPELINE_WORKFLOWS_INDEX.html"
    if not os.path.exists(panel_path):
        return web.Response(text="Painel nao encontrado.", status=404)
    html_body = open(panel_path, "r", encoding="utf-8").read()
    return web.Response(text=html_body, content_type="text/html", charset="utf-8")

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
    CATEGORY = "TacticsPVP/3D Pipeline"
    def done(self, modo_apenas_preview, arquivo_existente, animacao_preview, nome_arquivo, final_rigged_glb="", pipeline_report="", glb_path="", **kwargs):
        glb = _resolve_glb(arquivo_existente, final_rigged_glb or glb_path, modo_apenas_preview)
        m = trimesh.load(glb) if (glb and os.path.exists(glb)) else trimesh.creation.box()
        if isinstance(m, trimesh.Scene):
            meshes = [g for g in m.geometry.values() if isinstance(g, trimesh.Trimesh) and len(g.faces) > 20]
            m = trimesh.util.concatenate(meshes) if meshes else trimesh.creation.box()

        if glb and glb.lower().endswith(".obj"):
            ext = m.bounding_box.extents
            if len(ext) == 3 and ext[2] > ext[1] * 1.15:
                m.apply_transform(trimesh.transformations.rotation_matrix(-np.pi / 2.0, [1.0, 0.0, 0.0]))

        verts = torch.tensor(m.vertices, dtype=torch.float32)
        faces = torch.tensor(m.faces, dtype=torch.int64)
        norms = torch.tensor(m.vertex_normals, dtype=torch.float32).unsqueeze(0) if (hasattr(m, "vertex_normals") and m.vertex_normals is not None) else None
        uvs = None
        if hasattr(m.visual, "uv") and m.visual.uv is not None:
            uv_np = np.array(m.visual.uv, dtype=np.float32).copy()
            uv_np[:, 1] = 1.0 - uv_np[:, 1]
            uvs = torch.tensor(uv_np, dtype=torch.float32).unsqueeze(0)

        tex = None
        try:
            img = None
            if hasattr(m.visual, "material") and m.visual.material is not None:
                mat = m.visual.material
                if hasattr(mat, "baseColorTexture") and mat.baseColorTexture is not None:
                    img = mat.baseColorTexture
                elif hasattr(mat, "image") and mat.image is not None:
                    img = mat.image
            if img is None and glb and os.path.exists(glb):
                base_cand = os.path.splitext(glb)[0].replace("_paint_2x", "") + "_albedo2k.png"
                if os.path.exists(base_cand):
                    img = Image.open(base_cand).convert("RGB")
            if img is not None:
                if isinstance(img, np.ndarray):
                    img = Image.fromarray(img)
                if isinstance(img, Image.Image):
                    tex = torch.from_numpy(np.array(img.convert("RGB"), dtype=np.float32) / 255.0).unsqueeze(0)
        except Exception:
            pass

        mesh_obj = MESH(verts.unsqueeze(0), faces.unsqueeze(0), uvs=uvs, normals=norms, texture=tex, unlit=True)
        return {"ui": {"text": [f"GLB: {glb}\n{pipeline_report}"]}, "result": (mesh_obj,)}
