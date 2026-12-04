

# Resposta

### 📑 Plano de Execução — PASSO 5.4 (`autorig_V01.py`)

#### 1. Ajustar Giro Horizontal dos Pés (`align_extremity_rotation`)
- Atualizar as chamadas de `# Pé Esquerdo` e `# Pé Direito` em `align_extremity_rotation`:
  - Pivô: `arm_mw @ arm.pose.bones["mixamorig:LeftFoot"].head` (e `RightFoot`)
  - Filtros de ponta: `p.z <= 0.055 * target_h and p.y < -0.02 * target_h`
  - Para pé esquerdo: `p.x > 0.005 * target_h`
  - Para pé direito: `p.x < -0.005 * target_h`
  - `max_deg=45.0`

#### 2. Substituir Pilha de Modificadores (`INFLATE_MASK` -> `DISP_INFLATE` -> `SW`)
- Criar o vertex group temporário `INFLATE_MASK` em `donor_mesh`.
- Selecionar grupos contendo `"Hand"`, `"Foot"` ou `"Toe"` e atribuir peso `max(0.0, 1.0 - hf_w)` no `INFLATE_MASK`.
- Aplicar `DISP_INFLATE` com `vertex_group = "INFLATE_MASK"`, `strength = 0.016`, `mid_level = 0.0`.
- Aplicar `SW` (`SHRINKWRAP` único, `target = mesh_obj`, `NEAREST_SURFACEPOINT`, `ON_SURFACE`).
- Remover `SW_VACUUM` e `SM_RELAX` e remover `mask_vg` ao final.

#### 3. Ocultar `base_mesh` no Checkpoint Stage 2
- Em `if debug_dir:`, definir `if base_mesh: base_mesh.hide_set(True)` antes de salvar `sparring_stage2_shrinkwrap.blend`.
- Restaurar `if base_mesh: base_mesh.hide_set(False)` após salvar o arquivo (quando `stop_stage != 2`).

---

**Solicitação de Aprovação:**
Por favor, confirme se posso proceder com as alterações no arquivo `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\autorig_V01.py` conforme planejado acima.
