# Guia Operacional do Pipeline de Arte - Tactics-PvP

## 1. Lei da Imutabilidade Técnica dos Workflows
- Os grafos dos workflows (**Workflow 2D** e **Gerador 3D**) têm estrutura fixa e não devem ter seus nós alterados para variações de produção artística (exceto quando ocorrerem erros técnicos que exijam correção estrutural na causa raiz).
- Toda variação entre personagens, retratos, mortos-vivos ou props ocorre **exclusivamente alterando os parâmetros** (caixa **1. O Que Gerar**, prefixo de saída ou caminho da imagem no 3D).

## 2. Arquitetura Oficial de Pastas (Assets & Motor de IA)

### 2.1 Árvore de Arte e Produção (`J:\TacticsPVP_Art\`)
```text
J:\TacticsPVP_Art\
├── Characters\
│   ├── 01_Base_Library\                 # FONTE IMUTÁVEL (Nunca alterada por scripts)
│   │   ├── Raw_Bundles\                 # Pacotes CC0 originais (human-base-meshes-bundle-v1.4.1)
│   │   ├── Clean_Meshes\                # Malhas base limpas sem roupa/esqueleto prontas para Mixamo
│   │   └── Mixamo_FBX\                  # Animações originais baixadas do Mixamo (Idle, Idle_To, walking, Running, hit...)
│   │
│   ├── 02_Master_Rigs\                  # CORAÇÃO DO PIPELINE (Moldes Mestres + Templates 2D)
│   │   ├── MasterBody_F.blend           # Esqueleto padrão F (1.35m, 70 ossos + animações + ossos de física)
│   │   ├── MasterBody_M.blend           # Esqueleto padrão M (1.35m, 68 ossos + animações + ossos de física)
│   │   ├── Template_Master_F.png        # Guia 2D ortográfico 3-vistas (1728x896, #9E6B8E) do MasterBody_F
│   │   └── Template_Master_M.png        # Guia 2D ortográfico 3-vistas (1728x896, #9E6B8E) do MasterBody_M
│   │
│   ├── 03_WIP\                          # ARENA DE TESTES E AUDITORIA (Por Personagem)
│   │   └── [Classe]_[F/M]\              # Sheet 2D (3 vistas), manifest.json, _raw.glb, _clean.glb e _rigged.glb (auditoria completa)
│   │
│   └── 04_Ready_Godot\                  # PRODUÇÃO APROVADA (Pronta para o motor Godot 4)
│       ├── Characters\                  # [Classe]_[F/M].glb enxutos (Malha + Textura 2K + Esqueleto + Idle / Idle_To)
│       └── Animations\                  # Master_Animations_F.glb / M.glb (fonte para AnimationLibrary .tres)
│
├── Arenas\                              # Cenários, terrenos e props compartimentados por bioma
│   └── SharedProps\                     # prop_[bioma]_[nome]_v01.glb
├── Design\Pipeline\                     # Regras de arte (AI_ART_RULESET.yaml) e guias operacionais
├── VFX\                                 # Referências visuais (execução real feita via Shaders no Godot 4)
├── tools\                               # Utilitários auxiliares de pipeline
└── _obsoletos\                          # Legados e backups isolados (nunca lidos pelos workflows)
```

### 2.2 Árvore do Motor de IA & Automação (`J:\TacticsPVP_Art\AI\`)
```text
J:\TacticsPVP_Art\AI\
├── venv\                                # Ambiente Python isolado (PyTorch, OpenCV, Trimesh, Pillow)
└── ComfyUI\
    ├── models\                          # Checkpoints e pesos (Z-Image-Turbo, Qwen-3-4B, ControlNet Union 2.1, Hunyuan3D 2.1)
    ├── input\                           # Entradas temporárias de referência visual (quando usadas)
    ├── output\                          # Saídas brutas intermediárias do ComfyUI
    ├── user\default\workflows\          # Grafos imutáveis do ComfyUI:
    │   ├── Workflow_2D_Personagens.json # Geração de Character Sheets 3-vistas (Z-Image-Turbo + ControlNet)
    │   ├── Workflow_3D_Personagens.json # Escultura 3D, Textura 2K, AutoFix e AutoRig (Hunyuan3D + Blender)
    │   └── Workflow_2D_Props_Arenas.json# Geração de props e elementos de cenário
    └── custom_nodes\TacticsPVP_BlenderPipeline\
        ├── __init__.py                  # Registro dos nós customizados no ComfyUI
        ├── node_modular_2d_builder.py   # Construtor de prompts, máscara de cabelo Canny e fatiamento RGBA 3-vistas
        ├── node_postprocess_pipeline.py # Orquestrador 3D (AutoFix -> Pintura 2K -> AutoRig -> Exportação WIP)
        ├── node_texture_repair.py       # Reparo de textura e alinhamento de projeção
        ├── node_inspect_export_3d.py    # Validador e exportador final aprovado para 04_Ready_Godot\Characters\
        └── blender_scripts\             # Scripts executados em modo headless pelo Blender 5.2 LTS:
            ├── autofix.py               # Limpeza topológica, normalização 1.35m, unificação e decimação (<18k polys)
            ├── paint_2x_views.py        # Projeção de textura 2K a partir das 3 vistas ortográficas (unlit albedo)
            ├── segment_parts.py         # Segmentação de regiões para pesos e pintura dinâmica
            ├── autorig.py               # Transferência de esqueleto, pesos de pele/física e animações do MasterBody
            └── build_new_masters_from_rigged.py # Construtor dos moldes mestres a partir dos FBX do Mixamo
```

### 2.3 Integração Final com o Projeto Godot 4 (`J:\tactics-pvp\`)
- **Backup de Importação:** `J:\tactics-pvp\art_source\models\` (cópia limpa dos `.glb` aprovados).
- **Produção Final Godot:** `J:\tactics-pvp\assets\models\` e `assets\classes\` (carregando `character_animations.tres` como `AnimationLibrary` compartilhada via `src\view\character_model.gd`).

## 3. Textos Fixos do Workflow 2D (ComfyUI - Z-Image Turbo)
### Caixa 2. Regras Fixas Tactics-PvP (Positivo Fixo)
```text
stylized tactical fantasy art, 70% stylized 30% grounded realism, dark and ancient living world with sense of history, strong readable silhouette, 70% large primary shapes 20% medium shapes 10% controlled fine detail, low visual noise, dark cold muted palette 45% average saturation, 60% neutral base 30% class material 10% accent, no rainbow colors, weathered used materials 80% worn 20% aged, natural stone wood fabric leather and forged iron, controlled natural lighting with soft shadows, plain solid muted dusty magenta background #9E6B8E
```

### Nó Inferior (Prompt Negativo Fixo)
```text
neon, cyberpunk, rgb colors, rainbow palette, hyper saturated, perfect lighting, global glow, bloom, rim light everywhere, overexposed highlights, ai face, beauty influencer face, instagram face, plastic, chrome, factory new, mobile game, gacha, visual clutter, over detailed, ultra detailed, unreal render, octane render, floating hair, baked magic particles, glowing aura, multiple objects, cropped, cut off, background scenery, floor shadow
```

### Modificadores Rápidos para a Caixa 1. O Que Gerar
- **Personagem Padrão (Mixamo):** `50mm lens, full body front view, symmetrical A-pose with arms apart from torso, [DESCRIÇÃO DA CLASSE E ZONAS NEUTRAS CLARAS]`
- **Personagem Assimétrico / Morto-Vivo:** `50mm lens, full body front view, functional A-pose limbs separated, [DESCRIÇÃO DA ASSIMETRIA / PARTES FALTANDO E ZONAS NEUTRAS]`
- **Arcanista / Suporte:** `50mm lens, full body front view, strict symmetrical A-pose, circular astral silhouette, [DESCRIÇÃO E ZONAS NEUTRAS]`
- **Retrato (UI):** `85mm portrait lens, bust shot, natural skin texture with minor facial imperfections, [DESCRIÇÃO]`
- **Prop / Estátua de Arena:** `35mm lens, isolated single object centered, [DESCRIÇÃO DO PROP OU ESTÁTUA QUEBRADA]`

## 4. Regras de Pintura Dinâmica no Godot (Runtime)
- Toda unidade possui entre **2 e 3 zonas específicas** geradas em **tecido/couro neutro claro dessaturado** (linho cru ou cinza claro) na textura base.
- No Godot, o shader aplica uma máscara multiplicativa nessas zonas, preservando o desgaste (80% usado / 20% intemperizado) da textura e permitindo elevar a saturação da cor do time até **80%** em partida.
- Toda magia, aura ou explosão é gerada limpa de partículas no 2D/3D e executada dinamicamente via shaders e partículas no Godot.

## 5. Pipeline de Conversão 3D (Automação Blender)
O fluxo de conversão utiliza a automação do `TacticsPVP_BlenderPipeline` em duas fases (Auditoria Completa -> Produção Enxuta):

1. **Geração de Malha (Hunyuan3D):** A malha base é gerada em `03_WIP\[Classe]_[F/M]\` a partir das 3 vistas ortográficas validadas.
2. **Blender AutoFix (`autofix.py`):** Limpeza topológica, normalização de escala para `1.35m`, unificação e decimação (`<18k polys`).
3. **Projeção de Textura (`paint_2x_views.py` + `node_texture_repair.py`):** Projeção ortográfica de albedo 2K sem iluminação embutida sobre a malha 3D.
4. **AutoRig & Auditoria (`autorig.py` + `node_postprocess_pipeline.py`):** Transferência do esqueleto padrão de `02_Master_Rigs\MasterBody_[F/M].blend` (incluindo ossos de física `Breast_L/R` e `Hair_01..03`) e exportação do `_rigged.glb` completo na pasta `03_WIP` para inspeção de movimentos.
5. **Exportação Final Godot 4 (`node_inspect_export_3d.py`):** Após aprovação visual, exporta o `.glb` final enxuto (`Idle` + `Idle_To`) para `04_Ready_Godot\Characters\`, pronto para usar a `AnimationLibrary` compartilhada no Godot 4.
