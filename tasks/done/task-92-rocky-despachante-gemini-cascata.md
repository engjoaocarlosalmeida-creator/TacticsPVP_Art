# task-92-rocky-despachante-gemini-cascata

## Objective
Despachante do Gemini alternando entre os dois modelos de frente, com espera de 10s em falha de limite, sem devolver a task para a fila.

## Allowed Files
- C:\Users\joaoc\sala-tres\despachante_gemini.py

## Forbidden Files
- Qualquer outro arquivo. Modelos de 20/dia fora: so para especiais, nao entram na cascata.

## Exact Requirements
1. Backup datado do despachante antes da edicao.
2. Lista ordenada dos dois modelos de frente: gemini-3.5-flash-lite e gemini-3.1-flash-lite.
3. Em falha de limite por minuto (RPM/TPM) ou modelo sobrecarregado (503), esperar 10s e chamar o outro modelo com a mesma task, na mesma execucao, sem devolver para a fila.
4. Registrar no RESULT da task qual modelo executou e quantas trocas houve.
5. Estado no disco como prova continua valendo: hash antes/depois do arquivo permitido.

## Success Criteria
- py_compile do despachante rc=0.
- Teste com task simples: execucao completa registrada com modelo usado.
- Mover esta task para review ao terminar.

## Stop Criteria
- Se o despachante nao aceitar modelo por chamada, parar e registrar, sem editar outro arquivo.


## RESULT (Rocky)
- status: OK, aguardando review da Muse
- horario America/Sao_Paulo: 2026-12-13 02:44:31
- backup datado antes da edicao: C:\Users\joaoc\sala-tres\despachante_gemini.py.bak-pre-cascata-2026-12-13-0241
- hash SHA256 do despachante antes: e2913c8ed68caff341e54e0e11ad945eaacf63f77b160119d2d9cae95e3c7889
- hash SHA256 do despachante depois: 687184eaf9e305f5a565431513c7120b2cfc668c75d23e887bb16a1e671fa64c
- cascata ordenada (MODELOS_FRENTE): gemini-3.5-flash-lite -> gemini-3.1-flash-lite; modelos de 20/dia fora. O CLI aceita modelo por chamada (-m), entao a troca e passar o outro nome; sem Stop.
- limite/503: ErroLimiteGemini classificado no stderr inteiro (429, RESOURCE_EXHAUSTED, rate limit, quota, 503, UNAVAILABLE, high demand, overloaded) antes de truncar para o RESULT; espera 10s (ESPERA_TROCA_S) e chama o outro modelo com a mesma task, na mesma execucao, sem devolver para a fila.
- teto (decisao minha, task nao fixava): MAX_CHAMADAS_CASCATA=4 (2 passagens por modelo); esgotado, task vai para falhou como antes. Sem teto, os dois limitados prenderiam a fila em loop queimando cota.
- quota generica tambem troca: o erro real do CLI ("exceeded your current quota", metrica depois dos 500 caracteres truncados) nao separa RPM/TPM de diaria de forma confiavel no trecho visivel; trocar de modelo e o caminho barato nos dois casos (cota separada por modelo).
- erro que nao e limite/503 nao troca de modelo (sobe na hora, comportamento anterior).
- RESULT de cada task do Gemini agora registra: modelo que executou (ou ultima tentativa na falha), trocas de modelo e tentativas; relato na Sala tambem leva modelo e trocas.
- removi o override GEMINI_MODEL/model() (estava vazio no registro do usuario): a ordem da cascata e fixa, como a task pede. Se quiserem override de volta, e 2 linhas.
- prova no disco mantida: hash antes/depois do(s) Allowed Files + py_compile, sem alteracao = ERRO.
- py_compile do despachante no pc00: rc=0; --dry-run mostra cascata, espera 10s, max 4 chamadas, chave presente.
- simulacao sem gastar cota (monkeypatch no pc00): classificacao OK com textos reais do log (503 high demand, quota) e negativo (erro JSON da task-46); limite no 3.5 -> sucesso no 3.1 com 1 troca e espera [10]; erro comum sem troca; limite sempre -> 4 chamadas alternadas, 3 trocas, esperas [10, 10, 10], ultima tentativa registrada.
- teste real com task simples: task-gemini-teste-cascata-92.md executada e em tasks\review\, modelo que executou gemini-3.5-flash-lite, trocas 0, sala id 928, MENSAGEM = "depois-cascata-92" verificado no disco em teste_mao_gemini.py. A troca real nao foi forcada (nao queimei cota a provocar limite); o caminho da troca esta provado na simulacao.
- nota de escopo para a review: alem do arquivo permitido, o teste criou a task de teste acima (agora em review) e o Gemini alterou teste_mao_gemini.py, como nos testes simples anteriores; foi o que o criterio "teste com task simples" exigiu.
