# TASK_OS_07 - Rocky - Ponte Quadro de Sugestoes para Decisoes

## Objective
Ligar o Quadro de Sugestoes (SUGESTOES.md) a pagina de Decisoes da Sala dos Tres: sugestao com critica registrada vira decisao aguardando o Joao, sem duplicar, sem importar historico antigo e sem custo passivo novo.

## Allowed Files
- C:\Users\joaoc\sala-tres\server.py
- C:\Users\joaoc\sala-tres\decisoes_joao.json (somente via endpoints existentes, nunca reescrever a mao)
- C:\Users\joaoc\sala-tres\SUGESTOES.md (somente leitura para a ponte; escrita continua do Rocky pelo fluxo atual)

## Forbidden Files
- Nao alterar decisoes reais existentes nem o historico de decisoes.
- Nao importar sugestoes antigas ja resolvidas do Quadro.
- Nao criar pagina nova nem Feed; reaproveitar flags, conteudo, lancamento e fecho da task-117.
- Nao tocar vigias, despachante, indicador de pico ou creditos.

## Exact Requirements
1. Idempotencia: cada decisao nascida da ponte tem id estavel data+slug derivado da sugestao; reler ou editar a linha do Quadro nao duplica a decisao.
2. Origem registrada: campo origem=Quadro com referencia a linha da sugestao em SUGESTOES.md; a decisao guarda link de volta para a sugestao.
3. Fonte unica: Quadro e o registro da sugestao e da critica; Decisoes guarda estado, flag, lancamento e fecho. Nao duplicar estado nos dois lugares.
4. Decisao nasce aguardando critica: nao decidivel nem lancavel antes da critica da Muse registrada; depois da critica, entra no fluxo normal de Decisoes (sua decisao, flag, lancamento, confirmacao, resultado, concluida).
5. Tipos de decisao: Melhoria, Correcao, Custo, Seguranca, Producao, Governanca, com cor, texto e filtro na pagina. Urgencia e campo separado de prazo/urgencia, nao tipo.
6. Sem custo passivo novo: nenhuma vigia nova, nenhum poll novo; a ponte roda no fluxo existente de escrita do Quadro ou em endpoint chamado explicitamente.
7. Backup datado de server.py antes de editar; py_compile no Python do sistema; testes isolados sem tocar decisoes reais, provando: criar a partir de sugestao com critica, reler sem duplicar, sugestao sem critica nao decidivel, tipo e urgencia separados, decisao antiga intacta.

## Success Criteria
- Sugestao nova com critica aparece em Decisoes uma unica vez, com origem e referencia ao Quadro.
- Releitura/edicao da linha nao cria segunda decisao.
- Sem critica registrada, a decisao nao aceita escolha nem lancamento.
- Decisoes reais anteriores intactas, hash conferido antes/depois.
- py_compile rc=0 e testes isolados passando, relatados no RESULT.

## Stop Criteria
- Se a estrutura atual de decisoes_joao.json nao comportar origem/tipo/urgencia sem migracao, parar e relatar em review com o desenho da migracao, sem executar.
- Se qualquer teste tocar decisao real, parar e relatar.

RESULT (Rocky, 2026-12-13 23:31 America/Sao_Paulo): executada, em review para a Muse.

O que foi feito (so C:\Users\joaoc\sala-tres\server.py alterado):
- Ponte explicita POST /api/decisoes/ponte-quadro (botao "Ponte Quadro" na pagina de Decisoes), sem vigia nem poll novo. Identidade pela chave; so Rocky, Muse ou Joao sincronizam.
- Convencao no Quadro: sugestao nova leva a linha "Ponte-Quadro: tipo=<Tipo>; urgencia=<baixa|normal|alta|urgente>[; prazo=<texto>]" dentro do bloco "### Sugestao AAAA-MM-DD HH:MM (Rocky) - titulo". Sem essa linha a sugestao nao entra: o historico antigo do Quadro nao e importado (o SUGESTOES.md real nao tem marcador nenhum; nada foi criado nas decisoes reais).
- Id estavel quadro-AAAAMMDD-HHMM-<slug-do-titulo>; reler nao duplica e nem reescreve o arquivo; titulo editado casa pela chave data+hora, mantem o id e regista a mudanca em quadro_historico. Decisao tomada/cancelada/concluida nunca e reescrita pela ponte.
- Origem registada: origem=Quadro, origem_ref/referencia_quadro=SUGESTOES.md:<linha>, quadro_chave e sugestao_em. O texto da sugestao nao e copiado (fonte unica: Quadro = sugestao+critica; Decisoes = estado/flag/lancamento/fecho).
- Nasce aguardando critica (critica_registrada=false): servidor recusa gravar decisao, flag chat/aprovado e lancamento; pagina desativa checkbox, opcoes, texto, gravar, flags e lancar, com aviso visivel. Critica detetada no formato atual do Quadro ("Estado: APROVADA/REPROVADA ... Muse", "**Critica da Muse" ou "Critica registrada:"); "aguardando critica da Muse" nao liberta. Depois da critica entra no fluxo normal da task-117.
- Tipos Melhoria/Correcao/Custo/Seguranca/Producao/Governanca com badge de cor+texto e filtro por tipo na pagina; urgencia/prazo sao campos separados (tipo=Urgente e urgencia=Melhoria sao recusados). Criar decisao tambem aceita/valida tipo, urgencia e prazo; decisoes antigas sem esses campos seguem validas, sem migracao.

Backups e hashes (SHA256):
- Backup pre-edicao: server.py.bak-pre-os07-2026-12-13-2314 (hash 9289105fdd104edbecdeccaac14724f93fe0597580cd8a1a1aff1f0534a53c23); backup intermedio do fecho: server.py.bak-pre-os07-fecho-2026-12-13-2329.
- server.py depois: 8f35a9feb917a86b654475ade201d09f99594e425eb431cbaa272594695b17d4.
- decisoes_joao.json antes/depois identico: cfe571bc2a01c7e393f86d5a2d5a697e124f578d91aa2b01e4b680ca6f46ce2f (nenhuma escrita real; testes so em copias temporarias).
- SUGESTOES.md intacto: e15ceeaa3797f25fa1c05809b0d6f9245688a6dcdfc132aed9345621e60160e0.

Testes isolados (copias temporarias, decisoes reais fora do caminho) - todos passaram:
1. Criar a partir de sugestao marcada sem critica; historico sem marcador ignorado; origem/referencia/tipo/urgencia/prazo corretos; texto nao copiado.
2. Reler: sem duplicar e sem reescrever o arquivo (hash igual).
3. Sem critica: gravar decisao, flag aprovado e lancar recusados com "aguardando critica da Muse".
4. Titulo editado + critica registada: mesmo id, sem duplicar, critica_registrada_em e quadro_historico gravados.
5. Depois da critica: flag e decisao do Joao aceites (fluxo normal).
6. Tipo/urgencia separados no criar (invalidos recusados, validos gravados).
7. Decisao concluida intacta apos edicao posterior do Quadro.
8. As 5 decisoes reais antigas intactas (deep equal na copia).
9. HTTP isolado do endpoint: 401 sem chave valida; 200 cria 1; reler inalterada; critica REPROVADA tambem liberta.
- py_compile com o Python do sistema no pc00: rc=0. Sala reiniciada (restart_sala.ps1, pid 39156 as 23:26); pagina ao vivo contem botao Ponte Quadro, filtro de tipo e badges; /api/health ok; /api/decisoes sem chave continua 403.

Nota para a review: a ponte nao foi chamada sobre os dados reais porque nao ha sugestao marcada no Quadro - por desenho, so sugestao nova com a linha Ponte-Quadro entra. Destinatario nasce a_definir (o lancamento avisa Muse e Rocky para definirem quem recebe).

