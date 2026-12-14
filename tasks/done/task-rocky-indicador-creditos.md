# TASK — Indicador de creditos dos agentes nao locais

Executor: Rocky
Solicitante: Joao Carlos (12/12/2026), plano aprovado por ele
Arquitetura: Muse

## Objective
Criar o indicador de creditos dos agentes nao locais (Muse, Rocky, Copilot, Gemini, GPT, Hydrogen): secao no Space do Rocky chamada apenas "indicador de creditos", alimentada por registro em arquivo no pc00 que Muse e Rocky leem para decidir para quem enviar tasks.

## Allowed Files
- O Space do Rocky (slug rocky-custo-passivo), nova secao "indicador de creditos".
- Arquivo de registro de creditos em C:\Users\joaoc\sala-tres\ (nome registrado no RESULT), um registro por agente por dia.
- Leitura das fontes de uso disponiveis de cada agente.

## Forbidden Files
- Nao alterar o Space da Muse.
- Nao inventar numero: sem fonte, registrar "sem fonte"; GPT e Hydrogen sem numero, so estado.
- Nao gastar token so para medir credito.

## Exact Requirements
1. Testar primeiro a leitura de cota do Copilot (VS Code/conta GitHub) e do Gemini (Google AI Studio); registrar no RESULT o que foi possivel ler e o que nao foi.
2. Muse e Rocky: uso visivel na conta, registro direto.
3. GPT e Hydrogen: sinal de limite apenas — estado livre/perto do limite/limitado, com data do aviso e renovacao quando houver. Sem numero.
4. Registro diario por agente: saldo ou estado, cota quando houver, quando renova, fonte.
5. Secao "indicador de creditos" no Space do Rocky: bolinha verde/ambar/vermelha conforme a folga ate a renovacao, com "registrado ha X" visivel.
6. Erro pode acontecer e fica visivel, nao escondido: leitura que falha registra a falha; conserto vem com o caso real, nao antes.
7. Ao terminar, mover esta task para review\, nunca direto para done\.

## Success Criteria
- Registro de creditos existe no pc00 e Muse e Rocky conseguem le-lo.
- Secao "indicador de creditos" visivel no Space do Rocky com os seis agentes, sem numero inventado.

## Stop Criteria
- Se a leitura de Copilot ou Gemini exigir credencial nova ou gasto de token, parar essa parte e reportar, seguindo com o resto.

## RESULT (Rocky, 12/12/2026)
- Arquivo de registo: C:\Users\joaoc\sala-tres\creditos_agentes.jsonl (um registo por agente por dia; Muse e Rocky leem via SSH/sala-tres). Registos de 2026-12-12, registado_em 2026-12-12 17:14 -0300.
- Space rocky-custo-passivo: secao "indicador de creditos" alimentada via acao registarcreditos (upsert data+agente, sem rebuild); verificacao por lercreditos devolveu os seis agentes, falhas vazias. Estados no Space: Muse sem_fonte, Rocky sem_fonte, Copilot limitado, Gemini perto_do_limite, GPT livre (sem aviso registado), Hydrogen livre (sem aviso registado). Nenhum numero inventado; saldo/cota/renova null onde nao ha fonte.
- Teste de leitura Copilot: nao foi possivel ler saldo/cota. Sem gh CLI no pc00, Copilot CLI nao le login em sessao SSH e billing e interativo; quota do VS Code exigiria extrair credencial OAuth (nao feito, stop criteria). Estado a partir do relatorio medido em 2026-12-11: router Auto/Fusion com quota mensal estourada 12x, dia de renovacao desconhecido. Log GitHub Authentication com 429 em 2026-12-12 16:56 nao e saldo.
- Teste de leitura Gemini: nao foi possivel ler quota do Google AI Studio sem sessao de navegador; nao se gastou token so para medir (stop criteria). Gemini CLI nao tem comando de quota no --help. Estado a partir do relatorio de 2026-12-11: erros de quota concentrados no gemini-3.5-flash-lite, 429 de 250K tokens/min no free; TPM renova por minuto e RPD por dia, valores sem fonte.
- Muse e Rocky: sem fonte acessivel ao Rocky nesta leitura; registo direto quando o numero visivel na conta for postado.
- GPT e Hydrogen: sem numero por regra; nenhum aviso de limite encontrado na sala3 nem na memoria ate 2026-12-12, registado como sem aviso registado no arquivo e livre no Space.
- Falhas de leitura registadas de forma visivel no arquivo e nas notas, nao escondidas.

