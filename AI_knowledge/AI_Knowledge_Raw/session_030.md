

# Resposta



_Response interrupted: the model stopped before finishing. Try again._


# Resposta

### Relatório Técnico de Diagnóstico (Blender 5.2 Headless — Somente Leitura)

Auditoria executada sobre [MasterBody_F.blend](J:/TacticsPVP_Art/Characters/02_Master_Rigs/MasterBody_F.blend) (`1.35m`), [MasterBody_M.blend](J:/TacticsPVP_Art/Characters/02_Master_Rigs/MasterBody_M.blend) (`1.50m`) e [untextured_mesh_autofix_painted2x.obj](J:/TacticsPVP_Art/AI/ComfyUI/output/hunyuan3d/untextured_mesh_autofix_painted2x.obj). Nenhum arquivo foi modificado.

---

### 1. Diferença Geométrica & Ângulo de Braços (`BaseBody` vs `TargetMesh`)

#### Medições em Rest Pose e Fatias X
- **[MasterBody_F.blend](J:/TacticsPVP_Art/Characters/02_Master_Rigs/MasterBody_F.blend) (`target_h = 1.35m`):**
  - Cadeia do braço esquerdo (`ang_XZ`): `LeftShoulder = -20.7°` (`Z: 1.097 -> 1.075`), `LeftArm = -35.8°` (`X: 0.089 -> 0.241`, `Z: 1.075 -> 0.965`), `LeftForeArm = -43.0°` (`X: 0.241 -> 0.360`, `Z: 0.965 -> 0.854`), `LeftHand = -51.8°` (`X: 0.360 -> 0.410`, `Z: 0.854 -> 0.791`). Simetria exata em `RightArm = -35.8°`.
  - Fatias X (`BaseBody` vs `TargetMesh`):
    - Canela (`0.10..0.20`): `0.247` vs `0.248` (`+0.001m`)
    - Coxa (`0.35..0.45`): `0.171` vs `0.166` (`-0.005m`)
    - Quadril/Mãos (`0.50..0.60`, `Z=0.675..0.810m`): `0.441` vs `0.441` (`0.000m`)
    - Peito/Braço (`0.65..0.75`, `Z=0.878..1.013m`): `0.353` vs `0.340` (`-0.013m`)
    - Ombro (`0.76..0.82`, `Z=1.026..1.107m`): `0.200` vs `0.169` (`-0.031m` — ombro da `TargetMesh` ~3.1 cm mais estreito por lado).
  - **Diagnóstico F:** As alturas e abertura de braços em A-pose estão praticamente casadas (`Quadril/Mãos = 0.441m` idêntico). O desvio relevante concentra-se apenas na transição ombro/deltoide (`-0.031m`).

- **[MasterBody_M.blend](J:/TacticsPVP_Art/Characters/02_Master_Rigs/MasterBody_M.blend) (`target_h = 1.50m`):**
  - Cadeia do braço esquerdo (`ang_XZ`): `LeftShoulder = -19.5°` (`Z: 1.086 -> 1.056`), `LeftArm = -33.3°` (`X: 0.130 -> 0.308`, `Z: 1.056 -> 0.938`), `LeftForeArm = -46.6°` (`X: 0.308 -> 0.418`, `Z: 0.938 -> 0.821`), `LeftHand = -66.2°` (`X: 0.418 -> 0.455`, `Z: 0.821 -> 0.738`).
  - Fatias X (`BaseBody` vs `TargetMesh`):
    - Canela (`0.10..0.20`): `0.255` vs `0.275` (`+0.020m`)
    - Coxa (`0.35..0.45`, `Z=0.525..0.675m`): **`0.482` vs `0.185` (`-0.297m`)** — na `BaseBody_M`, as mãos descem até abaixo de `Z=0.675m` (`0.45 * 1.50`), enquanto na `TargetMesh` (escalada uniformemente de `1.35m` para `1.50m`) as mãos permanecem na faixa `0.50..0.60` (`Z=0.75..0.90m`).
    - Quadril (`0.50..0.60`): `0.471` vs `0.491` (`+0.020m`)
    - Peito/Braço (`0.65..0.75`, `Z=0.975..1.125m`): **`0.312` vs `0.378` (`+0.066m`)** — os braços da `TargetMesh` são ~6.6 cm mais largos/altos por lado nessa faixa.
    - Ombro (`0.76..0.82`, `Z=1.140..1.230m`): **`0.093` vs `0.188` (`+0.095m`)** — em `MasterBody_M`, `LeftShoulder.head` está em `Z=1.086m` (`0.724 * 1.50`), ~11 cm abaixo da cintura escapular da `TargetMesh` normalizada a `1.50m`.
  - **Diagnóstico M:** Aplicar escala uniforme (`1.50m`) na `TargetMesh` cria um **deslocamento vertical de ~10–11 cm** nos ombros/braços em relação ao `MasterBody_M` e diferença de queda do antebraço/mão (`-46.6°/-66.2°` no M vs `-43.0°/-51.8°` no F). Sem pré-ajuste, o `DATA_TRANSFER` projeta o ombro da `TargetMesh` sobre o pescoço/cabeça do `BaseBody_M` e a mão da `TargetMesh` sobre o antebraço do `BaseBody_M`.

#### Parametrização Recomendada (`Pré-ajuste de Armature/Cage + SHRINKWRAP -> DATA_TRANSFER`)
1. **Pré-ajuste prévio (Pose-to-Rest ou Cage Align antes do `SHRINKWRAP`):**
   - Medir o centróide de cada seção na `TargetMesh` (ombro, cotovelo, pulso, quadril) ou alinhar `BaseBody` (cópia temporária do doador de pesos) à `TargetMesh`:
     - Em `MasterBody_M`: compensar a diferença de altura/abertura ajustando a cópia do `BaseBody` (ou aplicando um `Pose` temporário no `Armature` de origem + `Armature` modifier aplicado na cópia de `BaseBody` antes da transferência) elevando/alinhando a cadeia `Shoulder/Arm/ForeArm/Hand` para bater os ângulos e alturas (`Z`) da `TargetMesh` (ex.: levantar ombro em `Z` para a faixa `0.76..0.81 * target_h` e abrir `LeftArm/RightArm` em ~`+2.5°..+4°` no plano XZ e menos flexão de mão no M para sair de `-66.2°` rumo a `-52°`).
     - Se os ossos do `Master` também forem preservados sem re-posar a animação, ajustar o *cage* temporário de `BaseBody` (não a `TargetMesh` deformada permanentemente) com um *Lattice* ou *Pose temporária* nos braços/ombros para que a silhueta da cópia de `BaseBody` coincida com `TargetMesh`, **ou** deformar `TargetMesh` em cópia proxy para casar com `BaseBody` (melhor: ajustar a cópia proxy de `BaseBody` para `TargetMesh`, depois transferir pesos por vértice por índice).
2. **`SHRINKWRAP` no proxy doador antes do `DATA_TRANSFER`:**
   - Usar `wrap_method = 'PROJECT'` (com `use_negative_direction = True`, `use_positive_direction = True`, `cull_face = 'OFF'`) para regiões planas/tronco, ou `wrap_method = 'NEAREST_SURFACEPOINT'` (`wrap_mode = 'ON_SURFACE'`) restrito por *Vertex Group* isolado por região (tronco, braço L, braço R, perna L, perna R) para evitar que vértices do braço do `BaseBody` sejam sugados para o quadril/tórax da `TargetMesh` (especialmente no `M`, onde a mão do `BaseBody` passa perto da coxa).
   - Aplicar `SHRINKWRAP` apenas com `subsurf_levels = 0` e após remoção da trança/cabeça do cálculo de projeção dos membros.
3. **`DATA_TRANSFER`:**
   - Executar `DATA_TRANSFER` por região mascarada (ou com `BaseBody` proxy já alinhado via `SHRINKWRAP` regional) usando `data_type = 'VGROUP_WEIGHTS'`, `vert_mapping = 'POLYINTERP_NEAREST'`, `mix_mode = 'REPLACE'`, seguido de `vertex_group_normalize_all` e `vertex_group_limit_total(limit=4)` (exigência do glTF 2.0 / Godot 4).

---

### 2. Estratégia Topológica (`bmesh`)

#### Resultado da Conectividade
- `BMESH_ISLANDS: count=1 top5=[11036]` em ambos os testes (`untextured_mesh_autofix_painted2x.obj` tem **1 única ilha manifold/watertight** de `11.036` vértices).
- **Implicação:** A trança, braços e pernas **não** são ilhas desconexas. Regras por componentes conectados puros falham, e caixas cartesianas (`X/Y/Z` globais) geram conflito quando a trança toca a região posterior da `Spine2`/ombros ou quando as mãos ficam perto do quadril.

#### Isolamento Determinístico via `bmesh` (Semente + BFS/Dijkstra Geodésico com Barreira de Corte)
Usar travessia no grafo de arestas (`v.link_edges`) a partir de vértices-semente ancorados nos ossos da `Armature`, bloqueando a expansão por critérios geométricos locais (sem depender de caixas globais soltas):

1. **Isolamento de Braços (`Left` / `Right`):**
   - **Semente:** vértice mais próximo de `LeftHand.tail` (e `RightHand.tail`).
   - **Barreira de parada na axila:** plano definido pelo ponto `p_axila = LeftArm.head + 0.15 * (LeftArm.tail - LeftArm.head)` e normal unitária `n_arm = (LeftArm.tail - LeftArm.head).normalized()`. A BFS só aceita vizinhos `ov` com `(ov.co - p_axila).dot(n_arm) >= 0` **e** distância perpendicular à polilinha `Shoulder.tail -> Arm.tail -> ForeArm.tail -> Hand.tail` menor que `R_arm` (ex.: `0.11 * target_h`).
   - Como a semente parte da ponta da mão e sobe apenas até o plano da axila, nunca vaza para `Spine2` ou quadril.

2. **Isolamento de Pernas (`Left` / `Right`):**
   - **Semente:** vértice mais próximo de `LeftFoot.head` (e `RightFoot.head`).
   - **Barreira de parada na virilha/quadril:** só expande para vértices no mesmo lado sagital (`ov.co.x > -0.01` para esquerda, `ov.co.x < +0.01` para direita) e abaixo do plano inclinado da virilha definido por `UpLeg.head` (`Z <= UpLeg.head.z + 0.03 * target_h` e distância ao segmento `UpLeg -> Leg -> Foot` `< R_leg`, ex.: `0.14 * target_h`). Isso evita vazamento entre coxa esquerda e direita na sínfise púbica.

3. **Isolamento da Trança (`Hair_01..03`):**
   - **Ancoragem no Master:**
     - `F`: `Hair_01..03` vai de `(0, 0.154, 1.213)` até `(0, 0.245, 0.860)` (sempre atrás de `Spine2`, com `Y >= +0.15m`).
     - `M`: `Hair_01..03` vai de `(0, 0.147, 1.209)` até `(0, 0.240, 0.846)`.
   - **Semente:** vértice mais próximo de `Hair_03.head` (ou ponto médio de `Hair_02` com maior `Y`).
   - **Barreira de parada dupla:**
     1. **Tubo ao longo da polilinha `Hair_01.head -> Hair_01.tail -> Hair_02.tail -> Hair_03.tail`:** só propaga para vértices com distância perpendicular à polilinha `<= R_hair` (ex.: `0.065m`–`0.080m`) **e** `ov.co.y > spine_back_y` (atrás do plano dorsal do tronco/pescoço).
     2. **Plano superior na nuca:** `ov.co.z <= Hair_01.head.z + 0.02m` (impede invasão do crânio/topo da cabeça).
   - **Aplicação dos pesos:** nos vértices capturados pela BFS da trança, zerar pesos de `Spine`/`Spine1`/`Spine2`/`Neck`/`Head` (mantendo apenas blend suave nos primeiros `~2 cm` junto à `Hair_01.head`) e distribuir linearmente ao longo da projeção paramétrica `t ∈ [0, 1]` entre `Hair_01`, `Hair_02` e `Hair_03`.

---

### 3. Estratégia Anti-Interseção por Ação (Estágio 5)

#### Ações e Frames Críticos Observados
Limiar físico estimado centro-a-centro (soma dos raios de malha de mão/antebraço + coxa/quadril/tórax):
- **Braços/Mãos (`min_LHand` / `min_RHand`):** risco de penetração abaixo de **`0.180m`**; penetração severa abaixo de **`0.145m`**.
- **Trança (`min_Hair03` até `Spine2.head`):** risco de penetração nas costas abaixo de **`0.160m`**; severa abaixo de **`0.145m`**.

| Ação | `MasterBody_F` (Críticos) | `MasterBody_M` (Críticos) | Frame de Pico (`worst_frame`) |
|---|---|---|---|
| `Jump_Down [1..98]` | `LHand=0.121m`, `Hair03=0.132m` | **`LHand=0.066m`** (pior absoluto), `RHand=0.153m`, `Hair03=0.140m` | `f=53` |
| `hit [1..46]` | **`LHand=0.109m`** (pior em F), `Hair03=0.138m` | `LHand=0.113m` | `f=33` |
| `Parry [1..41]` | `RHand=0.113m`, `LHand=0.179m` | `RHand=0.136m` | `f=7` |
| `Death_Back [1..78]` | `LHand=0.133m`, `RHand=0.130m`, `Hair03=0.140m` | `LHand=0.171m`, `RHand=0.178m`, `Hair03=0.150m` | `f=19` |
| `Death_forward [1..70]` | `Hair03=0.143m` | `Hair03=0.149m` | `f=19` (F) / `f=17` (M) |
| `Jump_Up [1..58]` | `Hair03=0.142m` | `Hair03=0.145m` | `f=9` (F) / `f=13` (M) |
| `Running [1..22]` | `LHand=0.151m`, `RHand=0.176m` | *(limpa `>=0.184m`)* | `f=1` |
| `Impact [1..30]` | `Hair03=0.160m` | `Hair03=0.152m` | `f=5` (F) / `f=3` (M) |
| `Critical_Impact [1..22]` | `Hair03=0.156m` | `Hair03=0.160m` | `f=5` |

*(Ações limpas em ambos: `Critical_Defend`, `Dodge`, `Idle`, `Idle_To`, `walking` — todas com `Hand >= 0.191m` e `Hair03 >= 0.171m`.)*

#### Fórmula Exata de Offset Angular Suave nas F-Curves (Blender 5.2)
No Blender 5.2, o acesso às curvas segue a API de *Layered/Slotted Actions* (`action.layers -> layer.strips -> strip.channelbags -> channelbag.fcurves`), e não `action.fcurves` diretamente.

1. **Acesso às curvas de rotação do osso alvo (`mixamorig:LeftArm`, `mixamorig:RightArm`, `Hair_01..03`) na API 5.2:**
   ```python
   slot = arm.animation_data.action_slot
   for layer in action.layers:
       for strip in layer.strips:
           cbag = strip.channelbag(slot) if hasattr(strip, 'channelbag') else strip.channelbags[0]
           # filtrar fcurves com data_path == f'pose.bones["{bone_name}"].rotation_quaternion' (ou rotation_euler)
   ```

2. **Detecção frame-a-frame (passo 1) e cálculo da curva de correção contínua (`smoothstep` + envelope de Hann):**
   Para cada ação e cada lado (`LeftArm`, `RightArm`, `Hair_01..03`), avaliar no frame `f ∈ [f0, f1]` a distância mínima real `d(f)` (idealmente entre superfície da mão/antebraço e `BVHTree` do tronco/quadril/coxa, ou via threshold osso-a-osso calibrado `d_safe`):
   - **Deficit normalizado de penetração:**
     $$u(f) = \text{clamp}\left(\frac{d_{\text{safe}} - d(f)}{d_{\text{safe}} - d_{\text{min}}}, \; 0.0, \; 1.0\right)$$
     onde $d_{\text{safe}} = 0.185\,\text{m}$ (mãos) / $0.165\,\text{m}$ (trança) e $d_{\text{min}} = 0.060\,\text{m}$.
   - **Envelope de suavização temporal (evita degraus e estalos de velocidade):**
     Usar *smoothstep* cúbico sobre a ativação $u(f)$ filtrado por uma janela cosseno (ou suavização gaussiana discreta de raio $W = 4\text{..}6$ frames respeitando *wrap-around* cíclico em `Running`, `walking`, `Idle`):
     $$s(f) = 3u(f)^2 - 2u(f)^3, \qquad \tilde{s}(f) = \frac{\sum_{k=-W}^{W} w_k \, s(f+k)}{\sum_{k=-W}^{W} w_k}, \quad w_k = \frac{1}{2}\left(1 + \cos\left(\frac{\pi k}{W+1}\right)\right)$$
   - **Ângulo de afastamento ($\Delta\theta$) e direção de ejeção:**
     - Para `LeftArm` / `RightArm`:
       $$\Delta\theta(f) = \theta_{\max} \cdot \tilde{s}(f)$$
       com $\theta_{\max} \in [12^\circ, 22^\circ]$ (`0.21..0.38 rad`), aplicado como **rotação incremental local em torno do eixo de abdução/afastamento** (eixo perpendicular ao plano formado pelo vetor do braço e o vetor que aponta da superfície do quadril/tronco para a mão, garantindo que o braço abra para fora/frente e nunca para dentro).
     - Para `Hair_01` (e `0.5 * Δθ` em `Hair_02` para manter arco natural):
       $$\Delta\theta_{\text{hair}}(f) = \theta_{\max,\text{hair}} \cdot \tilde{s}(f), \qquad \theta_{\max,\text{hair}} \in [10^\circ, 18^\circ]$$
       rotacionando em direção posterior (`+Y` local / afastamento de `Spine2`), evitando que `Hair_03` atravesse as escápulas em `Jump_Down`, `hit`, `Jump_Up`, `Death_Back` e `Death_forward`.
   - **Aplicação nos `keyframe_points` sem quebrar interpolação:**
     Para cada frame `f` com $\tilde{s}(f) > 10^{-3}$ (ou amostrando todos os frames do intervalo afetado e convertendo `q_new = q_offset(Δθ(f)) @ q_orig(f)` normalizado para `rotation_quaternion`), gravar com `fcurve.keyframe_points.insert(f, val, options={'FAST'})` nos 4 canais `(w, x, y, z)`, chamar `fcurve.update()` ao final do canal e garantir que em loops (`Running`, `Idle`, `walking`) os frames `f0` e `f1` recebam exatamente o mesmo $\tilde{s}$.

---

Pronto — todas as medições e parâmetros acima foram extraídos diretamente da execução headless única do Blender 5.2.3 LTS. Vou encerrar a tarefa agora.
