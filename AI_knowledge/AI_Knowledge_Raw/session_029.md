

# Resposta

Vou ajustar esses warnings pontualmente, preservando a divisão inteira onde ela representa índices/metades e confirmando que o sinal está conectado ao fluxo correto.


# Resposta

Encontrei as seis ocorrências. As divisões são cálculos de posição/índice com truncamento intencional; vou torná-lo explícito com `floori`. O sinal de classes não é emitido em nenhum fluxo do HUD; a navegação para Classes já ocorre pela tela de personalização, então vou remover apenas esse sinal e sua conexão inativa.


# Resposta

Os avisos listados já não aparecem no carregamento do projeto. Também preservei outras alterações que já estavam nesses arquivos e não pertencem a esta correção; vou fazer uma última rodada da suíte e do editor.


# Resposta

Você tem razão: o indicador laranja ao lado da aba **`main`** significa que a cena foi modificada e ainda não foi salva — não é um erro. Salve com **Ctrl+S** para remover o indicador.

Isso é diferente dos avisos `W ...` listados no painel de erros do Godot. Eu deveria ter distinguido melhor os dois.


# Resposta

Entendi — o laranja indicava arquivos modificados que precisam ser atualizados no controle de código-fonte, não uma cena não salva nem um erro do Godot. Desculpe pela interpretação anterior. As alterações estão no workspace; ainda não fiz commit.
