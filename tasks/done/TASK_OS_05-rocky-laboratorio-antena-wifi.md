# TASK_OS_05-rocky-laboratorio-antena-wifi

Executor: Rocky
Origem: TASK_OS_04 em done; liberdade de laboratorio do Joao Carlos no chat principal em 2026-12-13 13:25-13:28 America/Sao_Paulo: antena descartavel para experiencia e aprendizado do Rocky primeiro, limite e nao danificar outras pecas do pc00; firmware autorizado desde que comprove seguranca antes; tudo aprovado.

## Objective

Usar a antena Wi-Fi do pc00 como laboratorio de aprendizado: identificar modelo e chip exatos, testar driver mais novo de fonte oficial e avaliar firmware, gravando firmware somente se a prova de seguranca estiver completa antes. O pc00 esta no cabo, a conexao dele nao depende da antena.

## Allowed Files

- Relatorio novo em `C:\Users\joaoc\sala-tres\laboratorio-antena-wifi-2026-12-13.md`
- Este arquivo de task, apenas para acrescentar o RESULT e move-lo para `J:\TacticsPVP_Art\tasks\review\`
- Driver oficial da placa e, somente com a prova completa, firmware oficial do fabricante

## Forbidden Files

- Danificar ou arriscar outras pecas do pc00: proibido; a liberdade e so sobre a antena
- Firmware sem a prova completa registrada no relatorio antes de gravar: proibido
- Driver ou firmware de fonte nao oficial, pacote modificado ou origem duvidosa: proibido
- Login no roteador: fora desta task, depende da credencial do Joao
- Captura de sondas e dado de vizinho fora do pc00: fora desta task

## Exact Requirements

1. Identificacao: modelo exato da placa, chip, revisao de hardware, driver atual e firmware atual, conferidos no hardware e no sistema, nao so no nome do driver.
2. Antes de mexer: ponto de restauracao do Windows e registro do estado atual, para voltar atras.
3. Driver: procurar driver mais novo somente na fonte oficial do fabricante ou do chip, conferir hash ou assinatura, instalar, repetir scan e capacidades, comparar com a TASK_OS_04. Se nao houver driver oficial mais novo, registrar com prova e seguir.
4. Firmware, prova de seguranca antes de gravar, as quatro no relatorio: modelo e chip exatos conferidos; firmware oficial com hash conferido; backup do firmware atual e caminho de recuperacao; energia estavel e pc00 no cabo durante o processo. Faltando qualquer uma, nao gravar e registrar qual faltou.
5. Com a prova completa, gravar sem interromper, repetir scan e capacidades depois e comparar: modo monitor, promiscuo, bandas e estabilidade.
6. Relatorio de aprendizado em camadas: o que tentou, o que capturou, o que o limite provou e o que aprendeu. RESULT neste arquivo com caminho do relatorio e horario America/Sao_Paulo; mover um so para `review\`, nunca `done\`.

## Success Criteria

- Placa identificada por modelo e chip, driver testado ou ausencia oficial provada, firmware gravado com prova completa ou parada registrada com a prova que faltou.
- Nenhum risco a outras pecas do pc00, nenhuma fonte nao oficial, nenhum login no roteador.
- Comparacao antes/depois de scan e capacidades no relatorio.

## Stop Criteria

- Se qualquer passo arriscar o resto do pc00 ou exigir fonte duvidosa, parar e registrar, sem contornar.
- Um erro so: nao inventar outro caminho de flash nem avancar para captura sem nova aprovacao do Joao.

## RESULT
Executado pelo Rocky em 2026-12-13 13:29-13:36 America/Sao_Paulo. Relatorio: C:\Users\joaoc\sala-tres\laboratorio-antena-wifi-2026-12-13.md (8479 bytes, SHA256 1AF4D8ED5DAFF447E16DEE082E2E1FDCCAB45494DA694C0BEAE1809F161A7A96).
- Identificacao: chip Realtek RTL8188EE exato (PCI VEN_10EC DEV_8179 SUBSYS_819710EC REV_01, variante TP-Link International no INF), 1x1 so 802.11 b/g/n 2,4 GHz, compativel com TL-WN781ND; versao de hardware comercial nao sai do PCI, so etiqueta fisica. Driver 2024.0.4.208 (2019) WHQL assinado, firmware reportado so como "rtwlane", embutido no driver.
- Antes de mexer: ponto de restauracao 65 criado 13:30:45 America/Sao_Paulo e estado/hashes registados.
- Driver: nao ha oficial mais novo, provado nas tres fontes - Realtek para em 2023.56.0502.2017 (2018), TP-Link V3.20 "2025" e o Setup de 2018 reembalado e sem assinatura (baixado, inspecionado sem executar, hashes no relatorio, nao instalado), Windows Update 0 drivers. Nada instalado, sem downgrade.
- Firmware: NAO gravado. Prova 4 (energia/cabo) completa e chip exato, mas falta firmware oficial com hash (nao existe avulso) e backup/recuperacao oficial (nao existe ferramenta), e a versao de hardware sem etiqueta. Parada registada sem contornar.
- Scan antes 7 SSIDs/8 BSS e depois 9 SSIDs/11 BSS, todos 2,4 GHz, agregado sem SSID/BSSID fora do pc00; capacidades iguais (monitor e promiscuo Sem suporte). Radio desligado de volta, Ethernet 2 Up 1 Gbps, nenhuma outra peca tocada, sem login no roteador nem captura.
Movida para review para a Muse rever.

