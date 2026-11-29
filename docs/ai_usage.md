# Declaração de Uso de Inteligência Artificial Generativa

## 1. Identificação

- **Integrante:** Isabela Amorim de Paula.
- **Ferramenta utilizada:** ChatGPT (OpenAI).
- **Período de utilização:** novembro de 2026.

## 2. Finalidade da utilização

A inteligência artificial generativa foi utilizada como ferramenta de apoio nas seguintes etapas do trabalho:

- Planejamento do projeto e definição da metodologia experimental.
- Desenvolvimento dos códigos de análise exploratória e pré-processamento da base Yeast.
- Implementação dos módulos compartilhados de preparação dos dados e avaliação dos classificadores.
- Fundamentação teórica, elaboração do pseudocódigo e implementação do SVM.
- Definição e investigação dos hiperparâmetros.
- Implementação do classificador de referência (baseline).
- Interpretação das métricas, matrizes de confusão e resultados experimentais.
- Resolução de erros de implementação e execução.
- Revisão dos códigos desenvolvidos pelos integrantes.
- Elaboração da documentação técnica e organização do repositório.

## 3. Registro dos prompts

Durante as conversas, também foram fornecidos códigos, gráficos, tabelas e resultados experimentais para análise. As solicitações abaixo foram sintetizadas.

| Etapa | Síntese das solicitações realizadas |
|---|---|
| Planejamento | Organizar as etapas do trabalho e distribuir as responsabilidades entre os integrantes. |
| Análise exploratória | Auxiliar na investigação das características da base Yeast e na interpretação dos resultados. |
| Pré-processamento | Investigar as técnicas de preparação dos dados adequadas às características da base. |
| Metodologia | Auxiliar na definição de um protocolo experimental consistente para a comparação dos classificadores. |
| Baseline | Desenvolver e avaliar um classificador de referência baseado na classe majoritária. |
| SVM | Auxiliar na compreensão, fundamentação teórica e implementação do algoritmo. |
| Hiperparâmetros | Definir configurações experimentais e investigar seus efeitos sobre o desempenho do SVM. |
| Treinamento | Explicar o procedimento de treinamento do SVM e o tempo de execução observado. |
| Resultados | Interpretar as métricas, matrizes de confusão e desempenho individual das classes. |
| Depuração | Identificar e solucionar erros encontrados durante a execução dos códigos. |
| Integração | Auxiliar na verificação da consistência dos resultados dos classificadores. |
| Documentação | Elaborar explicações técnicas para os notebooks e organizar os resultados no GitHub. |

### 3.1. Planejamento e organização

- Analise os requisitos do trabalho e proponha uma divisão de responsabilidades entre os três integrantes do grupo.
- Sugira uma estrutura de repositório GitHub adequada para organizar os códigos, notebooks, resultados experimentais e documentação do projeto.

### 3.2. Análise exploratória e pré-processamento

- Auxilie na implementação de uma análise exploratória da base Yeast em Python, investigando os tipos de atributos, valores ausentes, duplicatas, estatísticas descritivas e distribuição das classes.
- Gere códigos para visualizar as distribuições dos atributos, identificar possíveis valores atípicos e investigar as correlações entre as variáveis.
- Analise os resultados obtidos e discuta quais características da base podem influenciar o desempenho dos classificadores.
- Considerando os registros duplicados, o desbalanceamento e as diferenças de dispersão entre os atributos, discuta quais técnicas de pré-processamento são adequadas.
- Auxilie na implementação de um módulo compartilhado para carregamento, preparação e separação dos atributos preditores e rótulos.

### 3.3. Metodologia experimental

- Proponha uma estratégia de avaliação que permita comparar os quatro classificadores utilizando as mesmas partições experimentais e considerando a existência de classes fortemente minoritárias.
- Explique a adequação das métricas de acurácia, precisão macro, recall macro e F1-macro ao problema investigado.
- Auxilie na implementação de um módulo de avaliação utilizando validação cruzada estratificada aninhada, com cinco folds externos e quatro internos, selecionando os hiperparâmetros pelo F1-macro.
- Explique como utilizar pipelines para evitar vazamento de informações durante o pré-processamento e a seleção de hiperparâmetros.

### 3.4. Implementação da baseline e do SVM

- Implemente um classificador de referência utilizando a estratégia de previsão da classe majoritária e explique sua importância para a avaliação dos demais algoritmos.
- Explique os fundamentos matemáticos do SVM, incluindo hiperplano, margem, vetores de suporte, margem flexível e funções kernel.
- Elabore um pseudocódigo do SVM multiclasse considerando a estratégia One-vs-One.
- Proponha e justifique uma grade de hiperparâmetros para o SVM, considerando os kernels linear e RBF, os parâmetros C e gamma, a ponderação das classes e diferentes estratégias de escalonamento.
- Auxilie na implementação e avaliação do SVM utilizando Scikit-learn e os módulos compartilhados do projeto.
- Explique o procedimento de treinamento realizado durante a validação cruzada aninhada e o tempo de execução observado.

### 3.5. Análise dos resultados

- Interprete os resultados experimentais do SVM, considerando as métricas agregadas, a variabilidade entre os folds e as configurações selecionadas.
- Analise a matriz de confusão e identifique as classes que apresentaram maiores dificuldades de classificação.
- Investigue a influência dos hiperparâmetros sobre o F1-macro utilizando os resultados da validação cruzada interna.
- Relacione os resultados da classificação com as características identificadas durante a análise exploratória.

### 3.6. Integração, revisão e documentação

- Auxilie na exportação dos resultados experimentais para arquivos CSV.
- Identifique e explique a causa dos erros encontrados durante a execução dos notebooks, sugerindo possíveis correções.
- Revise as implementações do KNN, Decision Tree e Random Forest, verificando sua conformidade com o protocolo experimental compartilhado.
- Implemente verificações de consistência dos resultados exportados, incluindo o recálculo das métricas a partir das previsões.
- Auxilie na elaboração das explicações técnicas, interpretações e conclusões dos notebooks.
- Auxilie na organização da declaração de utilização de inteligência artificial generativa, considerando os requisitos do trabalho.


## 4. Verificação das respostas

As respostas e os códigos produzidos pela ferramenta foram verificados por meio dos seguintes procedimentos:

- Execução dos códigos no Google Colab utilizando a base Yeast.
- Conferência das dimensões, distribuição das classes, registros duplicados e valores ausentes.
- Utilização de verificações automatizadas para validar a preparação dos dados e a consistência das partições experimentais.
- Comparação dos resultados da baseline com o comportamento esperado de um classificador de classe majoritária.
- Execução da validação cruzada aninhada e avaliação de 36 configurações do SVM.
- Recálculo das métricas a partir das previsões exportadas pelos classificadores disponíveis.
- Conferência da correspondência entre os resultados numéricos e as interpretações apresentadas na documentação.

## 5. Considerações finais

A utilização da inteligência artificial contribuiu para o desenvolvimento dos códigos, a compreensão dos conceitos e a organização do trabalho.

Os resultados experimentais apresentados foram obtidos mediante a execução dos códigos. A responsabilidade pela compreensão dos algoritmos, pela revisão das implementações e pela interpretação dos resultados permanece com os integrantes do grupo.

Este registro apresenta uma síntese retrospectiva das interações, não uma transcrição integral dos prompts originais.
