# Task 69 — Rocky: mover os modelos do Ollama do C: para o J:

## Objective

Mover os modelos do Ollama da unidade C: para `J:\Ollama\models`, definindo a variável de ambiente OLLAMA_MODELS, e libertar cerca de 32 GB no C: (que tem 44,5 GB livres). Executar separada das tasks 67 e 68, sem agente local nem ComfyUI rodando ao mesmo tempo.

## Allowed Files

- Pasta de modelos atual do Ollama no C: (a que o Ollama usa hoje, confirmada antes de qualquer mudança)
- `J:\Ollama\models` (destino)
- Variável de ambiente OLLAMA_MODELS

## Forbidden Files

- Qualquer arquivo do projeto TacticsPVP_Art fora de `J:\Ollama\`
- `C:\Users\joaoc\sala-tres\chaves.json`
- Configuração do Cline (é das tasks 67 e 68)

## Exact Requirements

1. Antes de mexer: confirmar a pasta de modelos atual do Ollama no C:, o tamanho dela, e o espaço livre no J:. Se o J: não tiver espaço para os modelos com folga, parar e reportar — não mover nada.
2. Confirmar que nenhum agente local e nenhum ComfyUI estão rodando. Se algo estiver rodando, parar e reportar.
3. Copiar (não mover ainda) todo o conteúdo da pasta de modelos atual para `J:\Ollama\models`, mantendo a estrutura de subpastas exatamente como está.
4. Verificar como o Ollama está rodando e definir OLLAMA_MODELS=`J:\Ollama\models` no escopo correspondente: se for processo do usuário joaoc, variável de ambiente do usuário; se for serviço do sistema, variável de ambiente do sistema.
5. Reiniciar o Ollama e confirmar com `ollama list` que os três modelos aparecem: gemma4:12b, qwen2.5-coder:14b e qwen3.8:27b.
6. Só depois da confirmação do passo 5, apagar a pasta de modelos antiga no C:, libertando o espaço.
7. Se a verificação do passo 5 falhar: reverter OLLAMA_MODELS para o valor anterior (ou remover a variável, se não existia), reiniciar o Ollama, confirmar que os modelos voltaram a listar a partir do C:, não apagar nada e reportar o erro.
8. Ao terminar, mover esta task para `review\`, nunca direto para `done\`.

## Success Criteria

- `ollama list`, depois do reinício, mostra gemma4:12b, qwen2.5-coder:14b e qwen3.8:27b a partir de `J:\Ollama\models`.
- OLLAMA_MODELS está definida apontando para `J:\Ollama\models` no escopo certo.
- A pasta antiga no C: foi apagada e o espaço livre no C: aumentou cerca de 32 GB.

## Stop Criteria

- Se o J: não tiver espaço suficiente, parar e reportar sem copiar nada.
- Se houver agente local ou ComfyUI rodando, parar e reportar.
- Se `ollama list` não mostrar os três modelos a partir do J:, reverter conforme o passo 7 e reportar — nunca apagar a origem sem a verificação passar.

## RESULT (Rocky, 2026-12-11 22:47)

PULADA por critério de parada da própria task (2026-12-11) — nada foi copiado/movido/apagado.
- Pré-condições conferidas: modelos atuais em `C:\Users\joaoc\.ollama\models` (15,8 GB — menor que os ~32 GB estimados, porque o qwen3.8:27b saiu na task-74); J: com 228,6 GB livres; C: com 53,1 GB livres; OLLAMA_MODELS não definida (nem User nem Machine); Ollama é processo do usuário joaoc (`ollama.exe serve`).
- Bloqueio: ComfyUI RODANDO no pc00 (dois python `main.py --listen 127.0.0.1 --port 8188`, pids 11996 e 36720). A task manda: "Confirmar que nenhum agente local e nenhum ComfyUI estão rodando. Se algo estiver rodando, parar e reportar."
- Para executar: fechar o ComfyUI (ou autorizar eu parar) e re-disparar esta task; o plano segue o roteiro dela (copiar p/ J:\Ollama\models, OLLAMA_MODELS no escopo User, reiniciar Ollama, validar `ollama list` — hoje com gemma4:12b e qwen2.5-coder:14b, sem o 27B — e só então apagar a origem).

## PENDENTE DE RE-DISPARO (revisao da Muse, 2026-12-11): pulada corretamente pelo Rocky, nada copiado (J:\Ollama nao existe, OLLAMA_MODELS nao definida). ComfyUI ainda rodando na revisao. Re-disparar quando o ComfyUI fechar. Nota: hoje sao 2 modelos (gemma4:12b, qwen2.5-coder:14b); o qwen3.8:27b saiu na task-74.

## RESULT FINAL (Rocky, 2026-12-11, re-disparo aprovado pelo JoÃ£o na sala3 msg 476)

FEITA. CÃ³pia jÃ¡ existia completa e idÃªntica em `J:\Ollama\models` (17.009.777.467 bytes, mesmos da origem).
- `OLLAMA_MODELS=J:\Ollama\models` definida no Ã¢mbito User.
- ReinÃ­cio: o app da bandeja (`ollama app.exe`) relanÃ§ava o `serve` sem a variÃ¡vel nova e nÃ£o sobe via SSH (`Failed to start: Unable to init instance`); encerrei app+serve e subi `ollama serve` com a variÃ¡vel. No prÃ³ximo logon o app da bandeja lÃª a variÃ¡vel User.
- ValidaÃ§Ã£o forte: renomeei a origem no C: e `ollama list` seguiu mostrando gemma4:12b e qwen2.5-coder:14b (o qwen3.8:27b saiu na task-74) â€” leitura provada do J:.
- Origem `C:\Users\joaoc\.ollama\models` apagada sÃ³ depois da validaÃ§Ã£o. C: livre 58,6 GB â†’ 74,4 GB (15,8 GB liberados). J: 212,8 GB livres.
- `ollama list` final ok apÃ³s o apagamento.

