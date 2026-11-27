# Guia Operacional do Pipeline de Arte - Tactics-PvP

## 1. Lei da Imutabilidade Técnica dos Workflows
- Os grafos dos workflows (**Workflow 2D** e **Gerador 3D**) têm estrutura fixa e não devem ter seus nós alterados para variações de produção artística (exceto quando ocorrerem erros técnicos que exijam correção estrutural na causa raiz).
- Toda variação entre personagens, retratos, mortos-vivos ou props ocorre **exclusivamente alterando os parâmetros** (caixa **1. O Que Gerar**, prefixo de saída ou caminho da imagem no 3D).

## 2. Mapa Oficial: Onde Salvar o Quê

| Tipo de Arquivo | Pasta Destino Oficial | Padrão de Nome |
| :--- | :--- | :--- |
| Conceito 2D Aprovado | J:\TacticsPVP_Art\Characters\Concepts\ | char_[classe]_[nome]_v01.png |
| Retrato 2D (85mm) | J:\TacticsPVP_Art\Characters\Portraits\ | portrait_[classe]_[nome]_v01.png |
| Modelo 3D Base (Hunyuan3D) | J:\TacticsPVP_Art\Characters\Models3D\ | char_[classe]_[nome]_v01.glb + .zip (Mixamo) |
| Modelo 3D Rigado (Mixamo) | J:\TacticsPVP_Art\Characters\Rigged\ | char_[classe]_[nome]_v01_rigged.fbx |
| Props e Estátuas de Arena | J:\TacticsPVP_Art\Arenas\SharedProps\ (ou bioma) | prop_[bioma]_[nome]_v01.glb |
| Backup de Importação | J:\tactics-pvp\art_source\models\ | Cópia limpa dos .fbx/.glb aprovados |
| Produção Final Godot | J:\tactics-pvp\assets\models\ e ssets\classes\ | Assets integrados com shaders dinâmicos |

## 3. Textos Fixos do Workflow 2D (ComfyUI - Z-Image Turbo)
### Caixa 2. Regras Fixas Tactics-PvP (Positivo Fixo)
`	ext
stylized tactical fantasy art, 70% stylized 30% grounded realism, dark and ancient living world with sense of history, strong readable silhouette, 70% large primary shapes 20% medium shapes 10% controlled fine detail, low visual noise, dark cold muted palette 45% average saturation, 60% neutral base 30% class material 10% accent, no rainbow colors, weathered used materials 80% worn 20% aged, natural stone wood fabric leather and forged iron, controlled natural lighting with soft shadows, plain solid muted dusty magenta background #9E6B8E
`

### Nó Inferior (Prompt Negativo Fixo)
`	ext
neon, cyberpunk, rgb colors, rainbow palette, hyper saturated, perfect lighting, global glow, bloom, rim light everywhere, overexposed highlights, ai face, beauty influencer face, instagram face, plastic, chrome, factory new, mobile game, gacha, visual clutter, over detailed, ultra detailed, unreal render, octane render, floating hair, baked magic particles, glowing aura, multiple objects, cropped, cut off, background scenery, floor shadow
`

### Modificadores Rápidos para a Caixa 1. O Que Gerar
- **Personagem Padrão (Mixamo):** 50mm lens, full body front view, symmetrical A-pose with arms apart from torso, [DESCRIÇÃO DA CLASSE E ZONAS NEUTRAS CLARAS]
- **Personagem Assimétrico / Morto-Vivo:** 50mm lens, full body front view, functional A-pose limbs separated, [DESCRIÇÃO DA ASSIMETRIA / PARTES FALTANDO E ZONAS NEUTRAS]
- **Arcanista / Suporte:** 50mm lens, full body front view, strict symmetrical A-pose, circular astral silhouette, [DESCRIÇÃO E ZONAS NEUTRAS]
- **Retrato (UI):** 85mm portrait lens, bust shot, natural skin texture with minor facial imperfections, [DESCRIÇÃO]
- **Prop / Estátua de Arena:** 35mm lens, isolated single object centered, [DESCRIÇÃO DO PROP OU ESTÁTUA QUEBRADA]

## 4. Regras de Pintura Dinâmica no Godot (Runtime)
- Toda unidade possui entre **2 e 3 zonas específicas** geradas em **tecido/couro neutro claro dessaturado** (linho cru ou cinza claro) na textura base.
- No Godot, o shader aplica uma máscara multiplicativa nessas zonas, preservando o desgaste (80% usado / 20% intemperizado) da textura e permitindo elevar a saturação da cor do time até **80%** em partida.
- Toda magia, aura ou explosão é gerada limpa de partículas no 2D/3D e executada dinamicamente via shaders e partículas no Godot.


