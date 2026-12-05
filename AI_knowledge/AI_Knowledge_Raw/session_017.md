

# Resposta



_Response interrupted: the model stopped before finishing. Try again._


# Resposta



_Response interrupted: the model stopped before finishing. Try again._


# Resposta



_Response interrupted: the model stopped before finishing. Try again._


# Resposta



_Response interrupted: the model stopped before finishing. Try again._


# Resposta



_Response interrupted: the model stopped before finishing. Try again._


# Resposta



_Response interrupted: the model stopped before finishing. Try again._


# Resposta



_Response interrupted: the model stopped before finishing. Try again._


# Resposta



_Response interrupted: the model stopped before finishing. Try again._


# Resposta

Diagnóstico técnico concluído em modo somente leitura com base em [autorig.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/blender_scripts/autorig.py), [autofix.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/blender_scripts/autofix.py), [node_inspect_export_3d.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/node_inspect_export_3d.py) e [Saída do Terminal 2.md](c:/Users/joaoc/Desktop/Saída%20do%20Terminal%202.md).

---

### 1. Matrizes & Espaço de Coordenadas (`Armature` vs `Mesh` vs `glTF`)

#### Por que `matrix_parent_inverse.identity()` explodiu/esmagou a malha no chão
No [autorig.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/blender_scripts/autorig.py), antes do parenteamento, `cm` (`Character_Rigged_Mesh`) passa por sucessivos `transform_apply(location=True, rotation=True, scale=True)` (linhas 38, 50, 54, 62, 68). Portanto:
- Os vértices `v.co` de `cm` estão gravados **em World Space Z-up** (pés em $Z = 0$, altura $1.35\text{ m}$ em $+Z$, frente em $-Y$).
- A matriz local/global de `cm` é a identidade: $M_{\text{world}}(\text{cm}) = I$.

Enquanto isso, no `.blend` mestre, `arm` (`Armature_Master_F`) possui rotação local $+90^\circ$ em $X$ ($R_x(+90^\circ)$) e escala $s = 1.0155$ (padrão de rig Mixamo importado de FBX, onde o espaço local do objeto Armature é Y-up em escala ~1/100 compensada no objeto). O `base_mesh` original compensa isso com $-90^\circ$ em $X$ (tanto que a linha 65 precisa usar `base_mesh.matrix_world @ v.co` para obter coordenadas Z-up).

No Blender, a matriz de mundo de um filho é:
$$M_{\text{world}}(\text{child}) = M_{\text{world}}(\text{parent}) \cdot M_{\text{parent\_inverse}} \cdot M_{\text{basis}}(\text{child})$$

Ao executar (linhas 169–170):
```python
mesh_obj.parent = arm
mesh_obj.matrix_parent_inverse.identity()
```
com $M_{\text{basis}}(\text{mesh\_obj}) = I$, você forçou:
$$M_{\text{world}}(\text{mesh\_obj}) = M_{\text{world}}(\text{arm}) \cdot I \cdot I = T \cdot R_x(+90^\circ) \cdot S(1.0155)$$

Consequências matemáticas diretas:
1. **Malha deitada/esmagada no chão:** Os vértices Z-up de `cm` passam a ser interpretados no espaço local Y-up de `arm` e sofrem $R_x(+90^\circ)$ (o eixo $+Z$ da altura vira $-Y$ no plano do chão, rotacionando o personagem de costas no solo com escala $1.0155$).
2. **Desalinhamento do Skin/IBM no glTF (`export_yup=True`):** O modificador `Armature` e o exportador glTF calculam as `inverseBindMatrices` ($\text{IBM}_j$) usando a transformação relativa entre `mesh` e `arm`:
   $$\text{BindTransform} = M_{\text{world}}(\text{arm})^{-1} \cdot M_{\text{world}}(\text{mesh})$$
   Com `matrix_parent_inverse = I` e `v.co` ainda em Z-up, os ossos de `arm` (cujas posições de repouso `b.head_local` estão em Y-up dentro do espaço de `arm`) ficam ortogonais aos vértices da malha (que estão em Z-up), gerando deformações/explosões de vértices ao aplicar a pose `Idle` e ao exportar com `export_yup=True`.

#### Relação exata e forma correta de parentear para `export_scene.gltf(export_yup=True)`
Como as 14 ações NLA de `MasterBody_F.blend` possuem keyframes em espaço local de `arm` (especialmente canais de translação em `mixamorig:Hips`), **não** se deve dar `transform_apply` em `arm` sem reescrever as F-Curves. Em vez disso, para que `mesh_obj` fique no espaço exato de `arm` **sem `matrix_parent_inverse` residual** (que frequentemente quebra `IBM`/hierarquia no Godot 4):

1. Mantenha `mesh_obj` alinhada no espaço global Z-up (`M_world == I`) durante `DATA_TRANSFER` e cálculos de distância.
2. No momento de parentear:
   ```python
   # Opção limpa (zera matrix_parent_inverse E traz os vértices para o espaço local de arm):
   mesh_obj.parent = arm
   mesh_obj.matrix_parent_inverse.identity()
   mesh_obj.matrix_basis = arm.matrix_world.inverted()
   bpy.ops.object.select_all(action="DESELECT")
   mesh_obj.select_set(True)
   bpy.context.view_layer.objects.active = mesh_obj
   bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
   ```
   Verificação matemática:
   - `transform_apply` multiplica cada vértice por $M_{\text{world}}(\text{arm})^{-1}$ (convertendo `v.co` para o espaço local de `arm`, exatamente como `base_mesh`!) e zera `matrix_basis = I`.
   - Assim: $M_{\text{world}}(\text{mesh}) = M_{\text{world}}(\text{arm}) \cdot I \cdot I = M_{\text{world}}(\text{arm})$.
   - Cada vértice permanece na mesma posição global ($M_{\text{world}}(\text{arm}) \cdot M_{\text{world}}(\text{arm})^{-1} v = v$), a relação `arm <-> mesh` é **identidade pura** ($I$), e o `export_scene.gltf(export_yup=True)` exporta `Skeleton3D` + `Skin` + `IBM` consistentes para o Godot 4.

*(Nota adicional vista em [Saída do Terminal 2.md](c:/Users/joaoc/Desktop/Saída%20do%20Terminal%202.md): o glTF exporter emitiu `WARNING: Multiple rotation mode detected for Breast_L / Breast_R`, indicando que `Breast_L`/`Breast_R` misturam modos de rotação entre `QUATERNION` e `XYZ` Euler nas NLA/actions do mestre — vale padronizar `pb.rotation_mode` antes do loop de NLA.)*

---

### 2. Transferência de Pesos (`DATA_TRANSFER` vs `BaseBody`)

Mesmo corrigindo as matrizes, o algoritmo atual de skinning em [autorig.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/blender_scripts/autorig.py) causa torções em ombros, axilas, peito e trança por **quatro razões estruturais**:

1. **`POLYINTERP_NEAREST` sem pré-ajuste de proporção/abertura de braços (linhas 71–78):**
   O `DATA_TRANSFER` projeta pesos por distância euclidiana entre a malha gerada por IA e o `base_mesh`. Como malhas geradas por Hunyuan3D variam em largura de ombros, cintura e ângulo dos braços (A-pose mais fechada ou mais aberta), vértices da face interna do braço ficam mais próximos da caixa torácica do `base_mesh` (absorvendo `Spine1`/`Spine2`/`Breast_L/R`) e vértices da axila/lateral do tronco ficam mais próximos do braço do `base_mesh` (absorvendo `LeftArm`/`RightArm`).
   *Observe também:* em [autofix.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/blender_scripts/autofix.py) (linha 44), há `bmesh.ops.symmetrize(..., direction="-X")`, o que garante simetria geométrica em X, mas não garante que a silhueta da malha coincida com `base_mesh`.

2. **Corte binário abrupto de Voronoi entre braços/ombros e tronco (linhas 116–163):**
   ```python
   if d_arm < d_body * 0.92:
       for vg in body_leg_vgs: vg.remove([v.index])
   else:
       for vg in arm_vgs: vg.remove([v.index])
   ```
   - `arm_bone_objs` inclui `"Shoulder"` (clavícula), `"Arm"` e `"Hand"`.
   - Para **todo** vértice abaixo de `0.785 * H_lim`, o script apaga **100%** dos pesos do grupo oposto com base em um limiar rígido (`d_arm < d_body * 0.92`).
   - Resultado: na junção deltoide/clavícula/peitoral/axila **não existe transição suave** entre `mixamorig:Spine2`, `mixamorig:Shoulder` e `mixamorig:Arm`. Um vértice recebe `1.0 Spine2` e o vértice vizinho recebe `1.0 LeftArm` (ou `1.0 LeftShoulder` sem `Spine2`), criando colapso de volume, "efeito papel dobrado" e torção no tronco/peito quando os braços descem ou balançam em `Idle`/`walking`.
   - Além disso, não há **nenhum passe de suavização** (`bpy.ops.object.vertex_group_smooth`) após a reatribuição manual.

3. **Caixa delimitadora rígida para `Hair_01..03` invadindo tronco/ombros e falhando na trança (linhas 85–106):**
   ```python
   is_long_hair = (0.48 <= rz < 0.88) and (v.co.y > 0.065 * H_lim) and (abs(v.co.x) < 0.14 * H_lim)
   ```
   - Qualquer geometria das costas, escápulas, capuz, gola ou armadura que ultrapasse $Y > 0.065 \cdot H$ ($8.8\text{ cm}$ atrás do centro) entre $48\%$ e $88\%$ da altura tem **todos os pesos de `Spine`/`Neck`/`Shoulder` removidos** e é amarrada a `Head` + `Hair_01..03`. Quando a cabeça/trança gira em `Idle` ou `walking`, as costas do personagem deformam junto com o cabelo.
   - Inversamente, se a trança da IA cair mais baixa que `0.48 * H` ou mais larga que `0.14 * H` (ou encostar em $Y \le 0.065 \cdot H$), ela escapa do filtro `is_long_hair` e mantém pesos transferidos de `Spine2`/`Shoulder`/`Arm` — fazendo a trança torcer e esticar junto com os ombros/costas.

4. **Uso de `arm_mw` versus `v.co`:**
   Nas linhas 112–123, `arm_segs` usa `arm.matrix_world @ b.head_local` (Z-up global) e `p = v.co` (Z-up global antes do parenteamento), o que é consistente *antes* de parentear, mas `arm_segs` compara distância até o **segmento do osso nu** sem considerar o raio anatômico do tronco/ombro (a clavícula `Shoulder` fica próxima à superfície do peito superior, ganhando vértices do tronco).

---

### 3. Alinhamento Frontal (`-Y` vs `+Y`)

O detector atual em [autorig.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/blender_scripts/autorig.py) (linhas 53–68):
```python
pts1 = [cm.matrix_world @ Vector(c) for c in cm.bound_box]
cm.location = (..., -0.5 * (min(v.y for v in pts1) + max(v.y for v in pts1)), ...)
...
foot_y = [v.co.y for v in mesh_obj.data.vertices if (v.co.z / target_h) < 0.045]
if foot_y and (sum(foot_y) / len(foot_y)) > 0.02:
    mesh_obj.rotation_euler = (0.0, 0.0, math.radians(180.0))
```

**Diagnóstico:** Esse detector **não é confiável** pelo acoplamento direto com a centralização via `bound_box`:
- A linha 53 centraliza $Y = 0$ pelo **ponto médio da bounding box do corpo inteiro**.
- Se o personagem tem trança longa, capa ou mochila projetada para trás ($+0.25\text{ m}$), o centro da bounding box desloca o tronco e os pés no sentido oposto!
- Cenário de falha clássico: se a malha importada vier de costas ($+Y$) mas com uma capa/trança/arma ou inclinação que puxe o centro da bbox de modo que a média dos pés fique em $Y \le +0.02\text{ m}$ (por exemplo $+0.015\text{ m}$), o threshold `> 0.02` **não dispara** e o personagem é rigado de costas para o esqueleto.

**Critério geométrico robusto (invariante à posição global em Y):**
Em vez de comparar `mean(foot_y)` contra um zero absoluto contaminado pela bbox, compare **pés vs. tornozelos/canelas** na própria malha (vetor relativo local):
1. `ankle_y = mean(v.co.y for v in verts if 0.065 <= v.co.z / target_h <= 0.12)`
2. `foot_y = mean(v.co.y for v in verts if v.co.z / target_h < 0.035)`
3. A ponta dos pés sempre aponta para a frente anatômica em relação aos tornozelos:
   - Se a frente é `-Y`, então $\text{foot\_y} - \text{ankle\_y} < 0$.
   - Se $\text{foot\_y} - \text{ankle\_y} > +0.005 \cdot H$, o personagem está de costas e deve ser girado $180^\circ$ em $Z$.
4. **Reforço adicional:** Alinhar `cm` ao `base_mesh` usando o centro de massa do **tronco/quadril** ($0.45 \le z/H \le 0.72$, $|x| < 0.12H$, filtrando extremos de trança/capa com mediana ou IQR em Y) em vez da bbox completa.

---

### 4. Plano Recomendado (Sem Executar — Ordem de Impacto)

1. **[Crítico] Corrigir espaço de matriz no parenteamento e `Armature` modifier ([autorig.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/blender_scripts/autorig.py)):**
   - Manter `cm` em World Space Z-up (`M_world == I`) durante alinhamento, `DATA_TRANSFER` e ajustes de peso.
   - Ao parentear `mesh_obj` em `arm`, fazer `mesh_obj.parent = arm`, `mesh_obj.matrix_parent_inverse.identity()`, `mesh_obj.matrix_basis = arm.matrix_world.inverted()`, e aplicar `transform_apply(location=True, rotation=True, scale=True)` em `mesh_obj` para converter os vértices para o espaço local de `arm` sem distorção e sem `matrix_parent_inverse`.
   - Antes de criar as NLA strips, garantir modo de rotação consistente nos pose bones (especialmente `Breast_L` / `Breast_R`) para eliminar os warnings do glTF exporter.

2. **[Alto Impacto] Substituir o corte binário de Voronoi por transição suave + Smooth de pesos ([autorig.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/blender_scripts/autorig.py)):**
   - Remover a deleção brusca `d_arm < d_body * 0.92` sobre `Shoulder`/`Arm` vs `Spine`.
   - Manter a separação rígida apenas abaixo do ombro/cotovelo (ex.: `ForeArm`/`Hand` não devem contaminar `Spine`/`Breast`, e `Hips`/`UpLeg` não devem contaminar `Arm`), preservando a zona de transição natural entre `Spine2 <-> Shoulder <-> Arm` vinda do `DATA_TRANSFER`.
   - Após limitar (`limit=4`) e antes de normalizar, aplicar `bpy.ops.object.vertex_group_smooth(group_select_mode='ALL', factor=0.5, repeat=3)` para eliminar degraus de deformação na axila e deltoide.

3. **[Alto Impacto] Melhorar alinhamento com `BaseBody` antes do `DATA_TRANSFER` e isolar `Hair_01..03` por proximidade aos ossos ([autorig.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/blender_scripts/autorig.py)):**
   - Antes do `DATA_TRANSFER`, opcionalmente usar um `SHRINKWRAP`/encaixe temporário em cópia auxiliar ou alinhar a `cm` pelo centro da pelve/coluna (`Hips`/`Spine`) ao invés da bbox global, e após o `DATA_TRANSFER` detectar vértices da trança por **distância aos segmentos reais de `Hair_01..03`** combinada com continuidade espacial (em vez da caixa fixa `y > 0.065 * H_lim` que invade o dorso).
   - Se a trança ainda receber resquícios de `Spine2`/`Shoulder`, zerar grupos de tronco/braço apenas nos vértices cuja menor distância seja claramente para a cadeia `Hair_01..03` (com transição suave para `Head` na raiz).

4. **[Médio Impacto] Trocar o detector frontal de `foot_y > 0.02` pelo vetor relativo `foot_y - ankle_y` ([autorig.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/blender_scripts/autorig.py)):**
   - Calcular `foot_y - ankle_y` (independente do deslocamento de bbox causado por trança/capa) para decidir o giro de $180^\circ$ em $Z$, garantindo que o personagem nunca fique invertido de costas para `MasterBody_F/M`.

---
*Observação:* Auditoria encerrada dentro do orçamento de leitura (apenas 1 rodada de leitura paralela nos arquivos indicados, sem edições ou execuções).
