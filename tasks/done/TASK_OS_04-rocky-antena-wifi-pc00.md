# TASK_OS_04-rocky-antena-wifi-pc00

Executor: Rocky
Origem: sugestao do Rocky na Sala msg 1040, critica da Muse msg 1041 aprovada com ajustes no Quadro, segunda aprovacao do Joao Carlos no chat principal em 2026-12-13 12:57 America/Sao_Paulo: plano em camadas, ver o que consegue capturar, depois incrementa.

## Objective

Testar em camadas o que a antena Wi-Fi do pc00 enxerga da rede, sem entrar em rede de ninguem: inventario, redes vizinhas, conectados contra inventario conhecido e capacidade de modo monitor. Captura de sondas fica fora desta task.

## Allowed Files

- Relatorio novo em `C:\Users\joaoc\sala-tres\antena-wifi-pc00-2026-12-13.md`
- Este arquivo de task, apenas para acrescentar o RESULT e move-lo para `J:\TacticsPVP_Art\tasks\review\`

## Forbidden Files

- Login no roteador sem credencial e aprovacao do Joao: proibido nesta task
- Instalar driver, programa ou servico: proibido
- Derrubar ou trocar a conexao do pc00: se o Wi-Fi for o uplink dele, parar antes da etapa 4 e registrar
- Captura de sondas, BSSID ou MAC de vizinho saindo do pc00: fora desta task, so com nova aprovacao
- Identificar pessoa: proibido; aparelho conectado desconhecido se registra por IP, nome visivel e fabricante, sem perseguir dono

## Exact Requirements

1. Etapa 1, inventario: placa Wi-Fi do pc00, driver, banda, canal e sinal da rede atual, so leitura.
2. Etapa 2, redes vizinhas: SSIDs visiveis, canal, banda e forca de sinal, so leitura, sem conectar em nenhuma.
3. Etapa 3, conectados: o que o pc00 enxerga da rede local, ARP e DHCP visivel, contra o inventario conhecido; o desconhecido 192.168.0.3 e prioridade, com IP, nome visivel se houver, fabricante pelo MAC e horarios observados. Sem login no roteador.
4. Etapa 4, capacidade: testar se a placa e o driver suportam modo monitor no Windows, sem instalar nada e sem derrubar a conexao. Se o Wi-Fi for o uplink do pc00, nao testar: registrar e parar. Resultado provavel e limite registrado com prova, e isso e sucesso da etapa.
5. Relatorio em camadas no arquivo permitido, uma secao por etapa, com o que foi capturado, o que nao foi e o limite provado. Expectativa registrada: MAC aleatorio nas sondas limita identificacao de quem ronda; conectado e identificavel, sonda nao.
6. RESULT neste arquivo com caminho do relatorio, resumo por etapa e horario America/Sao_Paulo; mover um so para `review\`, nunca `done\`.

## Success Criteria

- Relatorio com as 4 etapas, ou parada registrada antes da etapa 4 se o Wi-Fi for uplink.
- Nenhum login, instalacao, captura de sonda ou dado de vizinho fora do pc00.
- Desconhecido 192.168.0.3 caracterizado pelo que o pc00 enxerga, sem inventar dono.

## Stop Criteria

- Se alguma etapa exigir credencial, instalacao ou derrubar conexao, parar nela e registrar, sem contornar.
- Um erro so: nao inventar outra sonda nem avancar para captura sem nova aprovacao do Joao.

## RESULT
Executado pelo Rocky em 2026-12-13 13:00-13:03 America/Sao_Paulo. Relatorio: C:\Users\joaoc\sala-tres\antena-wifi-pc00-2026-12-13.md (5920 bytes).
- Etapa 1: TP-Link Wireless N PCI Express, driver Realtek 2024.0.4.208 de 26/05/2019, so 802.11 b/g/n em 2,4 GHz, desconectada; uplink do pc00 e o cabo Ethernet (192.168.0.4/24, gateway/DHCP 192.168.0.1).
- Etapa 2: radio estava desligado por software; ligado so para o scan, sem conectar, e desligado de volta com estado final confirmado Off. 11 SSIDs visiveis, todos 2,4 GHz, canais 1-11, tres a 100% de sinal. Sem BSSID registrado nem fora do pc00.
- Etapa 3: visiveis .1 roteador, .2, .3, .4 pc00, .5 (ARP sem ping, OUI global 70-FD-46, fabricante nao confirmado) e .6; .7 candidata a TV nao visivel nesta janela. Desconhecido 192.168.0.3: ping respondeu 13:00-13:01, TTL 64, sem nome DNS nem NetBIOS, MAC privado/aleatorio, fabricante nao sai do MAC, dono nao perseguido.
- Etapa 4: Wi-Fi nao e uplink; modo monitor Sem suporte e modo promiscuo Sem suporte, provado por netsh wlan show wirelesscapabilities, sem instalar nada e sem capturar.
Sem login no roteador, sem instalacao, sem captura de sondas, sem dado de vizinho fora do pc00. Movida para review para a Muse rever.
