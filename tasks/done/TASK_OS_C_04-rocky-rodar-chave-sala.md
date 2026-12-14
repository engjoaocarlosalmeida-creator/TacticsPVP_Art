# TASK_OS_C_04-rocky-rodar-chave-sala

## Objective
Rodar a chave da sala3 do Rocky, exposta em stderr em 2026-12-13, por decisao
no 4 do Joao (flag aprovado, id
rodar-a-chave-da-sala-do-rocky-exposta-e-20261213060515, sala3 msg 997).
Executada diretamente pelo Rocky (OS_C), sem perguntar de novo, conforme a
governanca.

## Allowed Files
- C:\Users\joaoc\sala-tres\chaves.json (so o campo Rocky; depois, correcao
  do nome do Joao estragado pela primeira escrita, sem tocar nos valores)
- ~/workspace/sala-tres/chaves.json no ambiente do Rocky (so o campo Rocky,
  modo 600)
- Reinicio do servidor da sala3 via restart_sala.ps1 (load_keys so corre no
  arranque; sem reiniciar, a chave antiga continuava valida em memoria)

## Forbidden Files
- Valores de chaves de qualquer participante (nunca impressos nem registados)
- Qualquer outro campo de chaves.json

## Exact Requirements
1. Confirmar o recebimento em POST /api/decisoes/confirmar com o id da decisao.
2. Gerar chave nova, gravar nos dois lados, reiniciar o servidor.
3. Provar: chave nova aceite como Rocky, chave antiga recusada.

## Success Criteria
- Confirmacao registada: confirmada_por=rocky, 2026-12-13T12:09:03-03:00.
- whoami com a chave nova: 200, name=Rocky. Com a antiga: 401 invalid key.
- Vigia da sala do Rocky recuperou sozinha apos a recusa breve (sala3
  1007/1008); todas as vigias leem chaves.json em runtime, nada mais a trocar.
- Nomes dos participantes conferidos no status apos o reinicio final.

## Execution Record (2026-12-13, America/Sao_Paulo)
- 12:09:03 confirmacao da decisao 4; 12:09:06 aviso na sala (msg 1002).
- Primeira tentativa falhou no decode UTF-8 da saida do pc00 (cp1252) depois
  de gravar no pc00 uma chave gerada nesse processo e perdida; o servidor
  ainda corria com a antiga, sem dano. Segunda tentativa, com decode cp1252,
  gravou os dois lados (hash12 confere), reiniciou (pid 35912) e provou
  nova=200 Rocky / antiga=401.
- Defeito meu: a escrita via PowerShell leu chaves.json sem UTF-8 e estragou
  o acento do nome do Joao no servidor (mojibake, sala3 msg 1009). Corrigido
  com Python em UTF-8, valor da chave do Joao intacto (mesmo hash12 antes e
  depois), servidor reiniciado outra vez (pid 33112), nomes conferidos.
- Fecho postado na sala3 msg 1012. Causa raiz a nao repetir: nunca reescrever
  chaves.json via PowerShell sem -Encoding utf8; usar Python UTF-8.

## Stop Criteria
Parar e reportar o erro exato ao Joao se qualquer prova falhar; nunca
imprimir valores de chaves para diagnosticar.
