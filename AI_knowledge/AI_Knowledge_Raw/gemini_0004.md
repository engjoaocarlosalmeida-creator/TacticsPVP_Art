# Prompted eu vou dar tarefas para eles editar arquivos mas eles ainda precisam fazer um pouco leitura para identificar de forma curta o que pode quebrar no código apos o edite. O que mais posso fazer apra ajudalos com esse objetivo ou esta tudo certo?

Data: 2026-12-03T15:59:05.842Z

---

.


1. O que ajustar na aba Customize (Skills) que você abriu
:



Review Team: Dispara revisões amplas (corretude, segurança, arquitetura, convenções, simplicidade, UX, confiabilidade, telemetria, testes, compatibilidade, documentação). .
, manter essa skill ativa não ajuda nesse fluxo e só ocupa espaço na listagem de skills disponíveis.

.



2. Como ajudar modelos de 12B–14B a lerem pouco e errarem menos no edit

Delimite o escopo de leitura no prompt: Peça explicitamente para lerem apenas as funções/classes afetadas e quem chama essas assinaturas (ex.: busca por nome de função/variável), evitando leitura integral de arquivos grandes.
Exija saída de risco curta e baseada em evidência: Em vez de pedir "avalie o impacto", peça algo como: "Após editar, liste no máximo 4 riscos objetivos de quebra (assinaturas alteradas, tipos/shapes esperados, chamadas externas ou efeitos colaterais), citando apenas o que foi verificado no código."
Separe edição e diagnóstico/validação: Mantenha cada pedido focado em uma responsabilidade por vez (ex.: editar o arquivo alvo; em seguida, rodar uma checagem pontual ou diagnosticar um ponto específico), sem deixar o modelo refatorar trechos vizinhos por conta própria.


3. Como estruturar a task para o agente
Se você for disparar essas tarefas no formato de change request controlada para seus agentes, siga exatamente esta estrutura:


### Objective
[Descrever em 1-2 frases a edição específica e o diagnóstico curto de possíveis quebras após o edit.]

### Allowed Files
* `caminho/do/arquivo_alvo.py` (ou lista restrita de arquivos permitidos)

### Forbidden Files
* Qualquer outro arquivo do repositório fora do escopo acima (incluindo arquivos de auditoria/saída não solicitados)

### Exact Implementation Requirements
* Ler apenas os trechos necessários do(s) arquivo(s) permitido(s) e referências diretas envolvidas na mudança.
* Aplicar apenas a mudança solicitada, sem refatorações não pedidas ou melhorias extras.
* Ao final, apresentar um resumo curto (máx. 5 bullets) do que pode quebrar após o edit, baseado estritamente no que foi lido/alterado.

### Success Criteria
* Edição aplicada corretamente nos arquivos permitidos.
* Lista curta e objetiva dos potenciais pontos de quebra pós-edit apresentada sem achismos.

### Stop Criteria
* Parar imediatamente após concluir o edit e o resumo curto de riscos, sem iniciar novas alterações ou leituras amplas não solicitadas.


4. Como está a configuração agora?
, contexto ajustado para caber na RTX 3060 de 12 GB e skills/escopo enxutos, você já tem um setup sólido para edições rápidas e diretas.


Quer que eu adapte esse modelo de task para algum arquivo ou script específico do seu projeto atual?
