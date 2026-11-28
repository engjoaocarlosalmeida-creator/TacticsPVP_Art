from .node_modular_2d_builder import NODE_CLASS_MAPPINGS as M2D, NODE_DISPLAY_NAME_MAPPINGS as D2D, WEB_DIRECTORY
from .node_free_vram import TacticsFreeVRAM
from .node_blender_autofix import TacticsBlenderAutoFix
from .node_paint_2x import TacticsPaint2XViews
from .node_blender_autorig import TacticsBlenderAutoRig
from .node_postprocess_pipeline import TacticsPostProcessGLB
from .node_inspect_export_3d import TacticsInspectAndExport3D

NODE_CLASS_MAPPINGS = {
    **M2D,
    "TacticsFreeVRAM": TacticsFreeVRAM,
    "TacticsBlenderAutoFix": TacticsBlenderAutoFix,
    "TacticsPaint2XViews": TacticsPaint2XViews,
    "TacticsBlenderAutoRig": TacticsBlenderAutoRig,
    "TacticsPostProcessGLB": TacticsPostProcessGLB,
    "TacticsInspectAndExport3D": TacticsInspectAndExport3D,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "TacticsCharacterSheet2D": "1. Gerador 2D Modular & Referencias",
    "TacticsExportCharacter2D": "2. Exportar Sheet 2D (Concept_Full)",
    "TacticsFreeVRAM": "3. Liberar VRAM + RAM",
    "TacticsBlenderAutoFix": "4. Blender: Arremate & Simetria (.obj Z-up)",
    "TacticsPaint2XViews": "5. Blender: Fatiar 2X & Pintura Unlit (.obj + .mtl)",
    "TacticsBlenderAutoRig": "6. Blender: Auto-Rigging & Fisica (.glb)",
    "TacticsPostProcessGLB": "7. Blender: Pipeline Completo 3D -> GLB",
    "TacticsInspectAndExport3D": "8. Visualizador 3D & Inspecao de Animacoes",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
