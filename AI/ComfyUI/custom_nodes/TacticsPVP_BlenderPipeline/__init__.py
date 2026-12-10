from .node_modular_2d_builder import NODE_CLASS_MAPPINGS as M2D, NODE_DISPLAY_NAME_MAPPINGS as D2D, WEB_DIRECTORY
from .node_free_vram import TacticsFreeVRAM
from .node_blender_autofix import TacticsBlenderAutoFix
from .node_blender_autorig import TacticsBlenderAutoRig
from .node_inspect_export_3d import TacticsInspectAndExport3D
from .node_mesh_material_baker import TacticsMeshMaterialBaker
from .node_paint_stages import TacticsPaintStage1Views
from .node_paint_stages import TacticsPaintStage2UV
from .node_paint_stages import TacticsPaintStage3Parsing
from .node_paint_stages import TacticsPaintStage4Project
from .node_paint_stages import TacticsPaintStage5Finish
from .node_paint_stages import TacticsPaintStage6Export

NODE_CLASS_MAPPINGS = {
    **M2D,
    "TacticsFreeVRAM": TacticsFreeVRAM,
    "TacticsBlenderAutoFix": TacticsBlenderAutoFix,
    "TacticsBlenderAutoRig": TacticsBlenderAutoRig,
    "TacticsInspectAndExport3D": TacticsInspectAndExport3D,
    "TacticsMeshMaterialBaker": TacticsMeshMaterialBaker,
    "TacticsPaintStage1Views": TacticsPaintStage1Views,
    "TacticsPaintStage2UV": TacticsPaintStage2UV,
    "TacticsPaintStage3Parsing": TacticsPaintStage3Parsing,
    "TacticsPaintStage4Project": TacticsPaintStage4Project,
    "TacticsPaintStage5Finish": TacticsPaintStage5Finish,
    "TacticsPaintStage6Export": TacticsPaintStage6Export,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "TacticsCharacterSheet2D": "Gerador 2D Modular & Referencias",
    "TacticsExportCharacter2D": "Exportar Sheet 2D (Concept_Full)",
    "TacticsFreeVRAM": "Liberar VRAM + RAM",
    "TacticsBlenderAutoFix": "Blender: Arremate & Simetria (.obj Z-up)",
    "TacticsBlenderAutoRig": "Blender: Auto-Rigging & 14 Animacoes (.glb)",
    "TacticsInspectAndExport3D": "Visualizador 3D & Exportar Godot (.glb)",
    "TacticsMeshMaterialBaker": "Tactics: Native Material Baker (360 -> OBJ)",
    "TacticsPaintStage1Views": "1. Vistas 2X",
    "TacticsPaintStage2UV": "2. UV e Triângulos",
    "TacticsPaintStage3Parsing": "3. Parsing SegFormer",
    "TacticsPaintStage4Project": "4. Projetar Pintura",
    "TacticsPaintStage5Finish": "5. Acabamento",
    "TacticsPaintStage6Export": "6. Exportar Pintura",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
