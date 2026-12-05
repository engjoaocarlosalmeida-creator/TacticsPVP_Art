

# Resposta

Executei a leitura completa do arquivo [autorig.py](J:/TacticsPVP_Art/AI/ComfyUI/custom_nodes/TacticsPVP_BlenderPipeline/blender_scripts/autorig.py) e identifiquei os pontos de alteração. Abaixo, apresento o plano detalhado para as 4 correções solicitadas na `TASK_RIG_PDCA2_FINAL`:

### Plano de Alteração

1.  **Detector Frontal Relativo**:
    *   Substituirei o bloco de detecção atual (baseado em `foot_y > 0.02`) pela lógica de comparação entre `ankle_y` (altura relativa 0.065-0.12) e `foot_y` (altura < 0.035), garantindo que a rotação ocorra apenas se o calcanhar estiver à frente do tornozelo.

2.  **Isolamento de Cabelo (`Hair_01..03`)**:
    *   Movimentarei a função `dist_to_seg` e a definição da matriz `arm_mw` para antes do processamento do cabelo.
    *   Criarei listas de segmentos para os ossos de cabelo (`Hair_01..03`) e de coluna/ombros (`Spine`, `Neck`, `Shoulder`).
    *   Para vértices no intervalo `0.42 <= rz < 0.88` e `v.co.y > 0.08 * H_lim`, calcularei `d_hair` e `d_spine`.
    *   O peso de cabelo será atribuído apenas se `d_hair < d_spine * 0.95`, evitando que o cabelo "invada" o dorso/costas do personagem.

3.  **Transição Suave nos Ombros e Smooth**:
    *   Refinarei a limpeza de pesos cruzados: a remoção automática de pesos do tronco/pernas ao detectar proximidade do braço será restrita aos grupos `ForeArm` e `Hand` (e vice-versa), preservando a transição original do `DATA_TRANSFER` na região `Spine2 <-> Shoulder <-> Arm`.
    *   Após o limite de 4 influências por vértice, aplicarei `vertex_group_smooth` (fator 0.5, 3 repetições) e normalização global.

4.  **Parenteamento e Matrizes**:
    *   Substituirei o parenteamento simples pelo bloco que redefine a `matrix_basis` com a inversa da armature e aplica todas as transformações, corrigindo problemas de escala ou posição ("explosão de matriz") ao exportar.

**Validação**:
*   Após as edições, executarei `python -m py_compile` para garantir a integridade sintática.

**Você aprova a execução destas alterações?**
