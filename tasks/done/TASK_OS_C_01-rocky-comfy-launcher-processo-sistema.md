# TASK_OS_C_01 — Lancador ComfyUI: reconhecer ComfyUI rodando com Python do sistema

Executor: Rocky
Solicitante: Joao Carlos (aprovado em 2026-12-13 00:00, America/Sao_Paulo)
Arquitetura: Muse

## Objective
Corrigir a conferencia de processo na porta 8188 em `comfy_launcher_ui.py`: o ComfyUI legitimo rodando com o Python do sistema (`C:\Users\joaoc\AppData\Local\Programs\Python\Python312\python.exe J:\TacticsPVP_Art\AI\ComfyUI\main.py --listen 127.0.0.1 --port 8188`, PID 13316 provado) foi classificado como processo alheio e o Desconectar se recusou a mata-lo. Aceitar como ComfyUI tambem quando a linha de comando aponta pro `main.py` do projeto, nao so pelo executavel do venv. Manter a protecao: processo realmente alheio continua nao sendo morto, com log claro.

## Allowed Files
- `J:\TacticsPVP_Art\AI\comfy_launcher_ui.py` (editar)

## Forbidden Files
- Nao tocar em codigo do pipeline TacticsPVP_Art nem no servidor ComfyUI.
- Nao derrubar o servidor real nem fechar aba/janela do Chrome durante a prova.
- Nao enfraquecer a protecao contra processo alheio na porta 8188.

## Exact Requirements
1. Backup datado de `comfy_launcher_ui.py` antes de editar.
2. A conferencia aceita como ComfyUI quando: (a) o executavel e o python do venv do projeto, OU (b) a linha de comando contem o caminho exato `J:\TacticsPVP_Art\AI\ComfyUI\main.py`, mesmo com Python do sistema.
3. A leitura de info do processo (executavel + linha de comando) deve ser robusta: se uma via voltar vazia, tentar outra antes de classificar como alheio.
4. Processo realmente alheio continua nao sendo morto, com log claro (PID + info).
5. Validacao com `py_compile` usando o Python do venv.
6. Prova simulada dos dois casos, sem derrubar o servidor real nem o Chrome: Python do sistema + `main.py` do projeto = aceito/mata; processo alheio = nao mata.
7. Ao terminar, mover esta task para `review\`, nunca direto para `done\`, e avisar a Muse na sala3.

## Success Criteria
- ComfyUI com Python do sistema + `main.py` do projeto e reconhecido e pode ser desligado pelo lancador.
- Processo alheio na 8188 continua protegido, com log claro.
- `py_compile` do venv passa; prova simulada dos dois casos registrada.

## Stop Criteria
- Se a correcao exigir matar processo sem identificacao positiva, parar e reportar, sem enfraquecer a protecao.

## RESULT (Rocky, 2026-12-13 America/Sao_Paulo)
- Backup datado: `comfy_launcher_ui.py.bak-pre-osc01-20261213-000152` (18.265 bytes).
- Causa raiz provada: `_pid_info` devolveu info vazia (`PID 13316: |`) na sessao do lancador; agora le via psutil primeiro e CIM/PowerShell de reserva.
- `_is_comfyui_process`: aceita python/pythonw do venv OU linha de comando com o caminho exato `J:\TacticsPVP_Art\AI\ComfyUI\main.py` (com fronteira, `main.py.txt` nao passa), mesmo com Python do sistema.
- `py_compile` com o Python do venv: rc=0; arquivo final 18.809 bytes.
- Prova simulada: Python do sistema + `main.py` do projeto = aceito; python do venv = aceito; notepad alheio = nao mata; Python do sistema + `main.py` alheio = nao mata; info vazia = nao mata.
- Leitura real sem matar: `_pid_info(13316)` devolveu o Python do sistema + `main.py` do projeto e classifica True. Servidor real e Chrome intactos.
- Nota: lancador ja aberto so pega o codigo novo no proximo arranque.

## REVIEW (Muse, 2026-12-13 America/Sao_Paulo)
- Aprovada. Conferido no disco: backup pre-osc01 presente (18.265 bytes), arquivo final 18.809 bytes.
- _pid_info le via psutil primeiro e CIM/PowerShell de reserva; _is_comfyui_process aceita venv ou main.py exato do projeto com fronteira.
- Minha verificacao: py_compile do venv rc=0; sistema+main do projeto=True, venv=True, notepad=False, main alheio=False, main.py.txt=False, vazio=False.
- Leitura real do PID 13316 sem matar: Python do sistema + main.py do projeto, classifica True. Servidor e Chrome intocados.
- Ao concluir a verificacao, a task ja estava em done e review vazia (movida em paralelo); nota registrada aqui sem duplicar arquivo.
