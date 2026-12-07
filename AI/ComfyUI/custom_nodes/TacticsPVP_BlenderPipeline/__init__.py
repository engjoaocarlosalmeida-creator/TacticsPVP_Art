from .node_modular_2d_builder import NODE_CLASS_MAPPINGS as M2D, NODE_DISPLAY_NAME_MAPPINGS as D2D, WEB_DIRECTORY
from .node_free_vram import TacticsFreeVRAM
from .node_blender_autofix import TacticsBlenderAutoFix
from .node_paint_2x import TacticsPaint2XViews
from .node_blender_autorig import TacticsBlenderAutoRig
from .node_postprocess_pipeline import TacticsPostProcessGLB
from .node_inspect_export_3d import TacticsInspectAndExport3D
from .node_mesh_material_baker import TacticsMeshMaterialBaker

NODE_CLASS_MAPPINGS = {
    **M2D,
    "TacticsFreeVRAM": TacticsFreeVRAM,
    "TacticsBlenderAutoFix": TacticsBlenderAutoFix,
    "TacticsPaint2XViews": TacticsPaint2XViews,
    "TacticsBlenderAutoRig": TacticsBlenderAutoRig,
    "TacticsPostProcessGLB": TacticsPostProcessGLB,
    "TacticsInspectAndExport3D": TacticsInspectAndExport3D,
    "TacticsMeshMaterialBaker": TacticsMeshMaterialBaker,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "TacticsCharacterSheet2D": "Gerador 2D Modular & Referencias",
    "TacticsExportCharacter2D": "Exportar Sheet 2D (Concept_Full)",
    "TacticsFreeVRAM": "Liberar VRAM + RAM",
    "TacticsBlenderAutoFix": "Blender: Arremate & Simetria (.obj Z-up)",
    "TacticsPaint2XViews": "Blender: Fatiar 2X & Pintura Z-Buffer (.obj + .mtl)",
    "TacticsBlenderAutoRig": "Blender: Auto-Rigging & 14 Animacoes (.glb)",
    "TacticsPostProcessGLB": "Blender: Pipeline Completo 3D -> GLB",
    "TacticsInspectAndExport3D": "Visualizador 3D & Exportar Godot (.glb)",
    "TacticsMeshMaterialBaker": "Tactics: Native Material Baker (360 -> OBJ)",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
