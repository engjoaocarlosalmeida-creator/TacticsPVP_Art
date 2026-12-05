# Prompted ola como vc faz taks de engenharia para mim?

Data: 2026-12-02T19:50:29.313Z

---

Quando você pede para eu estruturar ou criar tasks de engenharia para seus agentes, eu sigo um formato de change request controlada para manter cada tarefa pequena, verificável e segura:


Estrutura Padrão da Task

Objective: O que exatamente precisa ser resolvido ou entregue, com foco em uma única responsabilidade por task.
Allowed Files: Lista explícita de arquivos permitidos para leitura/edição e de arquivos proibidos (fora de escopo).
Exact Implementation Requirements: Requisitos técnicos objetivos, sem melhorias não solicitadas ou expansão de escopo.
Success Criteria: Evidências e verificações concretas que comprovam que a task foi concluída com sucesso.
Stop Criteria: Condições claras para interromper a execução (ex.: erro inesperado, ambiguidade ou bloqueio fora do escopo).

Princípios que Aplico

Separação de frentes: Divido implementação, validação e diagnóstico em tasks distintas.
Escopo restrito: Evito refatorações extras ou alterações paralelas não pedidas.
Mudanças reversíveis e rastreáveis: Priorizo alterações pequenas, com validação baseada em evidências reais (logs, testes, saídas), reduzindo o tamanho da transação sem perder a profundidade da análise.

Se quiser, me diga o contexto ou o problema atual e eu já escrevo a primeira task nesse formato.
