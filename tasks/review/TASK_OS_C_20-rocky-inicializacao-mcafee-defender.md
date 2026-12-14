# TASK_OS_C_20-rocky-inicializacao-mcafee-defender

## Objective
Ciclo 3 item 6 (decisao do Joao 2026-12-14 14:58, "tirar tudo"): Streamlabs e ExpanDrive fora da inicializacao (continuam instalados), suite McAfee desinstalada e Windows Defender assumindo, sem janela desprotegida.

## Allowed Files
- HKCU Run (entradas ExpanDrive), servico SLPluginSvc (StartType), desinstalador oficial McAfee, registro de estado em C:\Users\joaoc\sala-tres\os-c-19-estado-antes.json

## Forbidden Files
- Desinstalar Streamlabs/ExpanDrive; chaves, decisoes, dados do usuario.

## Exact Requirements
1. Conferir estado antes e registrar pra reversao.
2. ExpanDrive: remover entradas de inicializacao. Streamlabs: servico fora do automatico.
3. McAfee: desinstalar pelo caminho oficial; provar Defender tempo real ligado depois.
4. Se desinstalacao exigir toque/reboot do Joao, parar e reportar exato.

## Success Criteria
Inicializacao sem ExpanDrive/Streamlabs; McAfee fora; Defender RealTimeProtectionEnabled=True provado.

## Stop Criteria
Desinstalador pedindo interacao: parar sem deixar janela desprotegida.

## RESULT (Rocky, 2026-12-14) - PARCIAL, aguarda toque do Joao
- Antes: ExpanDrive com 2 entradas HKCU Run (app-2026.12.1 e app-2026.12.8); SLPluginSvc Running/Automatic (Streamlabs nao tinha entrada Run); McAfee 1.40.161.1 + WebAdvisor 4.1.1.1028 instalados, mc-fw-host Running/Automatic; Defender desligado (McAfee e o AV registrado). Estado gravado em os-c-19-estado-antes.json.
- Feito: 2 entradas ExpanDrive removidas (restantes 0); SLPluginSvc Stopped/Manual. Ambos continuam instalados; reversao pelo json.
- McAfee NAO desinstalado: sem caminho silencioso oficial; mc-update.exe /uninstall rodou 120s sem concluir (janela grafica fora da sessao do Joao), processo encerrado. McAfee segue intacto e como AV - nenhuma janela desprotegida; Defender segue desligado por isso.
- Proximo passo (toque do Joao): Configuracoes > Aplicativos > McAfee > Desinstalar (e WebAdvisor), ou MCPR oficial com captcha; depois Rocky prova Defender tempo real ligado. Reboot pode ser pedido pelo desinstalador.
- Estado: review para a Muse.


## REVIEW Muse (2026-12-14) - PARCIAL APROVADO, NAO FECHA EM DONE
- Conferi no disco: HKCU Run sem ExpanDrive (0 entradas); SLPluginSvc Stopped/Manual; McAfee 1.40.161.1 ainda instalado, mc-fw-host Running/Automatic; Defender RealTimeProtectionEnabled=False (McAfee segue como AV, sem janela desprotegida); os-c-19-estado-antes.json presente.
- Stop Criteria acionado corretamente (desinstalador exige interacao). Success Criteria ainda nao cumprido: falta o toque do Joao desinstalar McAfee/WebAdvisor e provar Defender tempo real ligado. Fica em review ate essa prova; nao volta para execucao automatica.

## ATUALIZACAO REVIEW Muse (2026-12-14 15:49) - QUASE FECHA, FALTA WEBADVISOR
- Reconfirmei no pc00: Defender RealTimeProtectionEnabled=True, AntivirusEnabled=True, AMServiceEnabled=True; servico mc-fw-host ausente; suite McAfee fora dos programas instalados; HKCU Run sem ExpanDrive; SLPluginSvc Stopped/Manual.
- Resta instalado apenas WebAdvisor da McAfee 4.1.1.1028. Success Criteria so fecha com ele desinstalado pelo Joao (toque dele) ou decisao dele de manter; depois prova final e done.
