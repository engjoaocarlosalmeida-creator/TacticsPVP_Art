# Prompted Me ajude configurar o Cline. Ja tenho modelos locais instalado pelo ollama

Data: 2026-12-03T15:45:38.588Z

---

Pela sua captura de tela, a configuração atual no Plan Mode já está quase pronta, mas há dois pontos importantes a ajustar: o provedor nativo do Ollama facilita o gerenciamento dos modelos e a janela de contexto padrão do Ollama (geralmente 2048 ou 4096 tokens) é muito curta para o Cline, que usa prompts extensos.


Siga os passos abaixo para concluir e otimizar a configuração:



Dicas rápidas para rodar o Cline com Ollama sem travamentos

Verifique o serviço no terminal: Se a lista de modelos não carregar no Cline, rode ollama list no terminal do VS Code (PS J:\TacticsPVP_Art>) para confirmar que o servidor do Ollama está ativo e listar os nomes exatos das tags instaladas.
Estratégia Plan vs. Act: Como você ativou modelos diferentes para cada modo, pode usar um modelo maior e mais analítico no Plan Mode (como o qwen3:14b) e um modelo mais leve e rápido (como um de 7B ou 8B parâmetros) no Act Mode para aplicar edições de código com menos latência.
