

# Resposta

### Plano de Execução: TASK_NEW_AUTORIG_PART1

Reescrita de [autorig.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/blender_scripts/autorig.py) com a nova arquitetura em 5 estágios cadenciados (`bpy.context.view_layer.update()` + `time.sleep(1.5)` entre estágios), implementando os **Estágios 1 e 2**:

---

#### Estágio 1: Normalização de Espaço, Pose REST e Matrizes (`[STAGE 1]`)
1. **Carregamento de Rig e Armature**:
   - Abrir `cfg["rig_blend"]` via `bpy.ops.wm.open_mainfile`.
   - Localizar `arm` (`ARMATURE`) e `base_mesh` (`BaseBody` ou primeira `MESH`).
2. **Pose REST e Limpeza de Transformações**:
   - Forçar `frame_set(0)`, `arm.data.pose_position = "REST"`, limpar `animation_data.action = None`.
   - Zerar `location`, `rotation_quaternion`, `rotation_euler` e `scale` em todos os `arm.pose.bones`.
3. **Importação e Unificação da Malha**:
   - Importar `cfg["input_mesh"]` (`NEGATIVE_Y` / `Z` para `.obj` ou `.gltf`).
   - Unificar múltiplas malhas se necessário com `join()`, aplicar transformações e renomear para `Character_Rigged_Mesh`.
4. **Garantia de Z-up, Escala e Alinhamento**:
   - Verificar Z-up: se `dy > dz * 1.15`, aplicar rotação X -90° e aplicar rotação.
   - Escalar para `target_h = float(cfg.get("target_height_m", 1.35))` e posicionar a base dos pés em `Z = 0.0`.
   - Alinhamento Frente/Costas: comparar `foot_y` vs `ankle_y`; se `(foot_y - ankle_y) > 0.005 * target_h`, aplicar rotação Z 180° e aplicar rotação.
   - Alinhamento do Tronco Y: ajustar posição Y de `mesh_obj` para casar com o centro Y do tronco de `base_mesh` na faixa `0.45 <= rz <= 0.78`.
5. **Cadência STAGE 1**:
   - `print("[STAGE 1] Normalizacao de espaco concluida.")`, `bpy.context.view_layer.update()` e `time.sleep(1.5)`.

---

#### Estágio 2: Proxy Alinhado + SHRINKWRAP + DATA_TRANSFER (`[STAGE 2]`)
1. **Criação da Malha Doadora (`donor_mesh`)**:
   - Duplicar `base_mesh` em modo `OBJECT` gerando a cópia temporária `donor_mesh`.
2. **Ajuste Suave de Proporções Ombro/Braço**:
   - Comparar a bounding box X/Z de `mesh_obj` vs `donor_mesh` nas faixas de ombro (`0.76..0.82`) e braço (`0.50..0.75`).
   - Se `abs(donor_shoulder_z - target_shoulder_z) > 0.03` (ex: `MasterBody_M`), aplicar ajuste vetorial de largura X e altura Z em `donor_mesh` sem alterar a `mesh_obj` do usuário.
3. **Shrinkwrap**:
   - Adicionar o modificador `SHRINKWRAP` em `donor_mesh` apontando para `mesh_obj` (`wrap_method = "NEAREST_SURFACEPOINT"`, `wrap_mode = "ON_SURFACE"`) e aplicar o modificador.
4. **Data Transfer de Vertex Groups**:
   - Garantir que `mesh_obj` possua Vertex Groups para todos os `arm.data.bones`.
   - Aplicar modificador `DATA_TRANSFER` (`vert_mapping = "POLYINTERP_NEAREST"`, `data_types_verts = {"VGROUP_WEIGHTS"}`) transferindo os pesos de `donor_mesh` para `mesh_obj`.
   - Aplicar modificador e excluir `donor_mesh`.
5. **Cadência STAGE 2**:
   - `print("[STAGE 2] SHRINKWRAP + DATA_TRANSFER concluidos.")`, `bpy.context.view_layer.update()` e `time.sleep(1.5)`.

---

#### Marcadores para Parte 2
- `# [STAGE 3]`
- `# [STAGE 4]`
- `# [STAGE 5]`

---

#### Validação
- Compilação do script com `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile`.

Por favor, confirme se posso prosseguir com a execução das alterações no código!


# Resposta

I have verified Blender 5.2's layered Action/Channelbag API (`layers -> strips -> channelbags -> fcurves`) and glTF exporter options. Now I will implement Stages 3, 4, and 5 in `autorig.py`.

_Response interrupted: the model stopped before finishing. Try again._
