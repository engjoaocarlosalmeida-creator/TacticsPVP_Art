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
    **D2D,
    "TacticsFreeVRAM": "4. Liberar VRAM + RAM",
    "TacticsBlenderAutoFix": "5. Blender: Arremate & Simetria (.obj Z-up)",
    "TacticsPaint2XViews": "6. Blender: Pintura 2K Unlit (.obj + .mtl + .zip)",
    "TacticsBlenderAutoRig": "7. Blender: Auto-Rigging & Fisica (.glb)",
    "TacticsInspectAndExport3D": "8. Visualizador 3D & Inspecao de Animacoes",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
