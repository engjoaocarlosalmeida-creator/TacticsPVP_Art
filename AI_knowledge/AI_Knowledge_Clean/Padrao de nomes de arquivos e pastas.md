# Padrões de Arquivos, Scripts, Nomes e Pastas — TacticsPVP Art Pipeline (Workflows 01 a 04)

> **Propósito:** Documento de referência única (*Single Source of Truth*) mapeando todos os diretórios, scripts Python/Blender, nós ComfyUI e contratos de arquivos dos Workflows 01 a 04.

---

## 1. Estrutura de Diretórios & Scripts do Projeto (`J:\TacticsPVP_Art\`)

```text
J:\TacticsPVP_Art\
├── .github\
│   └── copilot-instructions.md                      # Regras globais de arquitetura, Zero-Hardcode e cadência
├── PIPELINE_STANDARDS.md                            # Este documento de padrões e contratos
├── Characters\
│   ├── 01_Concept_2D\                               # Referências e conceitos iniciais
│   ├── 02_Approved_Sheets\                          # Folhas de personagem aprovadas
│   ├── 03_WIP\<Character_Name>\                     # Pasta ativa de trabalho por personagem (ex: Lutador_F)
│   └── 04_Godot_Ready\<Character_Name>\             # Ativos finais prontos para importação no Godot 4.x
└── AI\
    └── ComfyUI\
        ├── user\default\workflows\                  # Grafos JSON dos fluxos ComfyUI
        │   ├── 01_Workflow_Concept_2D.json
        │   ├── 02_Workflow_3D_Malha_Base.json
        │   ├── 03_Workflow_3D_Pintura_2K.json
        │   └── 04_Workflow_3D_AutoRig_Godot.json
        ├── models\onnx\
        │   └── segformer_b2_clothes.onnx            # Modelo semântico 18 classes (offline, 110 MB)
        ├── output\
        │   └── _audit_autofix\                      # Checkpoints visuais e JSONs de auditoria da Etapa 02
        └── custom_nodes\
            └── TacticsPVP_BlenderPipeline\          # Pacote de nós customizados do pipeline 3D
                ├── __init__.py                      # Registro dos nós no ComfyUI
                ├── node_mesh_material_baker.py      # Nó ComfyUI: Pintura 360° -> Segmentação -> Materiais Nativos
                ├── node_blender_autofix.py          # Nó ComfyUI: Invoca Blender 5.2 em background
                ├── core\
                │   ├── mesh_cluster_segmenter.py    # Clusterização geométrica e perceptual CIE LAB
                │   ├── segformer_3d_voter.py        # Votação semântica multi-vista 3D (SegFormer ONNX)
                │   └── manifest_resolver.py         # Leitura do manifest.json e atribuição MAT_01..MAT_NN
                └── blender_scripts\
                    ├── autofix_V01.py               # Orquestrador interno do Blender (Stage 2.1 -> 2.3)
                    ├── mesh_sanitize.py             # Stage 2.1: Orientação, escala e Voxel Remesh condicional
                    ├── mesh_retopo.py               # Stage 2.2: InstantMeshes + Transferência BVH por normal
                    └── mesh_uv_bake.py              # Stage 2.3: Vertex Groups, UV Seams, Bake AO/Normal & Export
```

---

## 2. Convenção de Nomes de Personagem (`<Character_Name>`)
* **Formato:** `<Classe>_<Genero>` em PascalCase com underscore (`Lutador_F`, `Lutador_M`, `Mago_F`, `Escudeiro_M`, `Aprendiz_F`, `Cavaleiro_M`).
* **Regras:** Sem acentos, sem espaços e idêntico em todas as pastas, arquivos e nós do ComfyUI.

---

## 3. Contratos de Arquivos por Workflow (01 a 04)

### Workflow 01 — `01_Workflow_Concept_2D` (Geração de Vistas e Manifesto)
* **Arquivos gerados em `Characters\03_WIP\<Character_Name>\`:**
  * `Concept_Full_<Character_Name>.png` — Conceito de corpo inteiro.
  * `01_Front_<Character_Name>.png` — Vista frontal ortogonal limpa.
  * `02_Side_<Character_Name>.png` — Vista lateral ortogonal.
  * `03_Back_<Character_Name>.png` — Vista traseira ortogonal.
  * `prompt_3d.txt` — Prompt descritivo da silhueta e materiais.
  * `manifest.json` — Contrato semântico contendo `character_description` e `visual_parts`.

---

### Workflow 02 — `02_Workflow_3D_Malha_Base` (Malha Base, Materiais Nativos & Retopologia)
* **Scripts responsáveis:** `node_mesh_material_baker.py`, `core\*.py`, `node_blender_autofix.py`, `blender_scripts\*.py`.
* **Arquivos gerados em `Characters\03_WIP\<Character_Name>\`:**
  * `<Character_Name>_raw_painted360.obj` / `.mtl` / `.jpg` — Malha bruta com textura 360° do Hunyuan3D.
  * `<Character_Name>_raw.obj` / `.mtl` — Malha segmentada com materiais nativos (`MAT_01_*`...`MAT_NN_*`).
  * `<Character_Name>_raw_materials.json` — Metadados dos materiais (`id`, `material_name`, `source_noun`, `anatomical_zone`, `rig_behavior`, `mean_rgb`, `face_count`).
  * `<Character_Name>_autofix.obj` / `.mtl` — Malha retopologizada em pé (`NEGATIVE_Z / Y`), com UV limpa e seams por material.
  * `<Character_Name>_autofix.glb` — Malha com Vertex Groups (`MAT_01_*` e `GRP_*`) e materiais separados para a Etapa 03.
  * `<Character_Name>_autofix_ao_bake.png` — Mapa Ambient Occlusion 2048×2048 (OIDN denoised).
  * `<Character_Name>_autofix_normal_bake.png` — Normal Map 2048×2048 (16-bit).
  * `<Character_Name>_autofix_report.json` — Relatório técnico final de topologia, materiais e Vertex Groups.
* **Checkpoints em `AI\ComfyUI\output\_audit_autofix\`:**
  * `stage0_01_raw_painted.obj`, `stage0_02_materials_resolved.obj`, `stage0_03_materials_report.json`
  * `stage1_01_clean_sym.obj`
  * `stage2_03_highpoly_segmented.obj`
  * `stage3_01_mesh_locked.glb`, `stage3_02_ao_bake.png`, `stage3_02_normal_bake.png`, `stage3_03_autofix_report.json`

---

### Workflow 03 — `03_Workflow_3D_Pintura_2K` (Texturização Estilizada 2K Unlit & Atlas)
* **Entradas obrigatórias:**
  * `Characters\03_WIP\<Character_Name>\<Character_Name>_autofix.glb`
  * `Characters\03_WIP\<Character_Name>\<Character_Name>_autofix_ao_bake.png`
  * `Characters\03_WIP\<Character_Name>\<Character_Name>_autofix_normal_bake.png`
  * `Characters\03_WIP\<Character_Name>\<Character_Name>_raw_materials.json`
  * `Characters\03_WIP\<Character_Name>\01_Front_<Character_Name>.png`
* **Arquivos gerados em `Characters\03_WIP\<Character_Name>\`:**
  * `<Character_Name>_albedo_2k.png` — Mapa Base Color estilizado 2048×2048 com iluminação suave e AO multiplicado.
  * `<Character_Name>_roughness_2k.png` — Mapa de rugosidade 2048×2048 derivado por comportamento (`RIGID`, `DEFORM`, `DYNAMIC`).
  * `<Character_Name>_idmap_2k.png` — Mapa de ID de cores por material para máscara e retoques.
  * `<Character_Name>_textured.glb` — Malha consolidada com atlas UV único 2K e Vertex Groups preservados.

---

### Workflow 04 — `04_Workflow_3D_AutoRig_Godot` (Esqueleto Humanoide, Pesos & Exportação Godot)
* **Entradas obrigatórias:**
  * `Characters\03_WIP\<Character_Name>\<Character_Name>_textured.glb`
  * `Characters\03_WIP\<Character_Name>\<Character_Name>_raw_materials.json`
* **Arquivos gerados em `Characters\04_Godot_Ready\<Character_Name>\`:**
  * `<Character_Name>_rigged.glb` — Personagem com esqueleto compatível com `Skeleton3D` / `AnimationTree` do Godot 4.x, skinning limpo (peças `RIGID` sem deformação elástica) e escala real em metros.
  * `<Character_Name>_albedo_2k.png` — Textura Albedo 2K final.
  * `<Character_Name>_normal_2k.png` — Normal Map 16-bit 2K final.
  * `<Character_Name>_roughness_2k.png` — Roughness Map 2K final.
  * `<Character_Name>_godot_manifest.json` — Metadados finais de ossos, materiais e bounds de colisão para o jogo.

---

## 4. Convenções Internas de Materiais & Vertex Groups
* **Materiais Nativos:** `MAT_<NN>_<CleanNoun>` (ex.: `MAT_01_GingerHair`, `MAT_02_PeachSkin`, `MAT_03_LeatherPants`, `MAT_04_LeatherBelt`, `MAT_05_MedievalLeather`, `MAT_06_UpperClothes`).
* **Vertex Groups por Material:** Mesmo nome exato do material (`MAT_<NN>_<CleanNoun>`), sem duplicar o prefixo `MAT_`.
* **Vertex Groups Macro-Anatômicos:** `GRP_<ZONA>` (`GRP_HEAD`, `GRP_UPPER_TORSO`, `GRP_WAIST`, `GRP_LEGS`, `GRP_LOWER_BODY`).
