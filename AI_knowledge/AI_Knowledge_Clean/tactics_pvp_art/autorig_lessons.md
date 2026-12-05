\# AutoRig - Lições Consolidadas



\## Objetivo



Registrar problemas recorrentes, causas raiz e decisões técnicas validadas do pipeline AutoRig do TacticsPVP.



\---



\## Regra 01 - Trabalhar em World Space durante alinhamento



Durante:



\- alinhamento da malha

\- transferência de pesos

\- cálculo de distâncias



a malha deve permanecer em World Space Z-Up.



Evitar alterar o espaço do mesh antes da transferência de pesos.



\---



\## Regra 02 - Parenting Armature exige atenção ao espaço local



Problema observado:



\- mesh deitada

\- personagem esmagado

\- skin deformada

\- explosões após export GLTF



Causa:



Uso incorreto de matrix\_parent\_inverse em conjunto com armatures importadas.



Verificar sempre:



\- matrix\_parent\_inverse

\- matrix\_basis

\- espaço local da armature

\- espaço local do mesh



antes da exportação final.



\---



\## Regra 03 - Data Transfer não deve confiar em proximidade pura



Problema:



Vértices de braço recebendo pesos de tronco.

Vértices de tronco recebendo pesos de braço.



Consequência:



\- ombros quebrados

\- axilas colapsadas

\- peitoral deformado



Lição:



Transferência automática de pesos precisa de filtros anatômicos adicionais.



\---



\## Regra 04 - Cortes binários geram deformações



Problema:



Remover 100% dos pesos de uma região com limiares rígidos.



Consequência:



Criação de transições abruptas entre:



\- Spine

\- Shoulder

\- Arm



Lição:



Sempre preferir transições suaves e posterior suavização dos pesos.



\---



\## Regra 05 - Aplicar smoothing após reatribuição de pesos



Após:



\- correções de grupos

\- limpeza de influência

\- redistribuições automáticas



executar suavização antes da normalização final.



Objetivo:



Reduzir artefatos em:



\- ombros

\- deltoides

\- axilas



\---



\## Regra 06 - Tranças e cabelos longos exigem tratamento dedicado



Problema:



Cabelo recebendo pesos de tronco.

Tronco recebendo pesos de cabelo.



Sintomas:



\- trança torcendo

\- costas acompanhando movimento da cabeça



Lição:



Detectar cabelo por proximidade óssea e não apenas por caixas delimitadoras.



\---



\## Regra 07 - Detector de orientação baseado em bbox não é confiável



Problema:



Capas, tranças e acessórios alteram o centro da bounding box.



Consequência:



Personagem pode ser considerado invertido mesmo estando correto.



Lição:



Preferir métricas anatômicas relativas.



Exemplo:



\- pés

\- tornozelos

\- pernas



\---



\## Regra 08 - Exportações GLTF exigem consistência



Validar antes da exportação:



\- escala

\- orientação

\- armature

\- pesos

\- modos de rotação



Qualquer inconsistência nessa etapa tende a aparecer posteriormente dentro do Godot.



\---



\## Erros recorrentes observados



\- mesh deitada após parenting

\- explosão de vértices após exportação

\- ombros deformados

\- axilas colapsadas

\- cabelo contaminando tronco

\- tronco contaminando cabelo

\- personagem invertido

\- warnings de rotação no exportador GLTF



\---



\## Princípio Geral



Resolver primeiro:



1\. espaço de coordenadas

2\. alinhamento

3\. transferência de pesos

4\. suavização

5\. exportação



Nunca atacar a exportação antes de validar pesos e coordenadas.

