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

---

# Declaração de Uso de Inteligência Artificial Generativa — Erick Raposo

## 1. Identificação

- **Integrante:** Erick Raposo.
- **Ferramenta utilizada:** Gemini (Google Antigravity).
- **Período de utilização:** novembro de 2026.

## 2. Finalidade da utilização

A inteligência artificial generativa foi utilizada como ferramenta de apoio nas seguintes etapas do trabalho:

- Compreensão dos requisitos do enunciado e alinhamento com o protocolo experimental compartilhado do grupo (`docs/experimental_design.md` e `src/`).
- Estudo do funcionamento teórico, critérios de divisão, controle de complexidade e formulação matemática dos algoritmos Árvore de Decisão (*Decision Tree*) e *Random Forest*.
- Elaboração do pseudocódigo detalhado do algoritmo *Random Forest*.
- Estruturação e implementação dos notebooks `04_decision_tree.ipynb` e `05_random_forest.ipynb` utilizando os módulos compartilhados `preprocessing.py` e `evaluation.py`.
- Definição e justificativa das grades de hiperparâmetros avaliadas na validação cruzada estratificada aninhada.
- Interpretação das métricas, análise da influência dos hiperparâmetros, leitura das matrizes de confusão e redação da fundamentação teórica e conclusões dos notebooks.

## 3. Registro dos prompts

| Etapa | Síntese das solicitações realizadas |
|---|---|
| Compreensão do projeto | Explicar a divisão de tarefas, a documentação do projeto (`problem_statement.md` e `experimental_design.md`) e o protocolo de validação cruzada aninhada. |
| Fundamentação teórica | Explicar detalhadamente o funcionamento da Árvore de Decisão (CART, Gini, Entropia) e do Random Forest (*bagging*, seleção aleatória de atributos e pseudocódigo). |
| Implementação | Implementar os notebooks de Árvore de Decisão e Random Forest seguindo o padrão do repositório com `preprocessing.py` e `evaluation.py`. |
| Hiperparâmetros | Explicar a composição das 48 configurações de cada grade e justificar a escolha de cada hiperparâmetro em comparação com o SVM. |
| Análise e redação | Completar a fundamentação teórica, interpretação dos resultados, análise de hiperparâmetros, matrizes de confusão, conclusões e referências nos notebooks. |

### 3.1. Compreensão do enunciado e protocolo experimental

- Explique a documentação do projeto (`problem_statement.md` e `experimental_design.md`) e como minha parte (Árvore de Decisão e Random Forest) se integra ao restante do grupo.
- Explique o conceito de matriz de confusão e como a avaliação será conduzida no trabalho.

### 3.2. Fundamentação teórica e pseudocódigo

- Explique detalhadamente o funcionamento dos algoritmos Árvore de Decisão e Random Forest, incluindo critérios de impureza (Gini e Entropia), amostragem *bootstrap*, seleção aleatória de atributos e o pseudocódigo detalhado do Random Forest.

### 3.3. Implementação e experimentação

- Implemente os notebooks da Árvore de Decisão e do Random Forest seguindo o padrão do repositório e utilizando os módulos compartilhados `preprocessing.py` e `evaluation.py`.
- Explique a formação das 48 configurações testadas na grade de hiperparâmetros e justifique cada decisão metodológica em relação ao protocolo experimental e ao SVM.

### 3.4. Análise dos resultados e documentação

- Complete a fundamentação teórica, a interpretação das métricas, a análise dos hiperparâmetros, a discussão das matrizes de confusão, as conclusões e as referências nos notebooks `04_decision_tree.ipynb` e `05_random_forest.ipynb`.

## 4. Verificação das respostas

As respostas e os códigos gerados pela ferramenta foram verificados por meio dos seguintes procedimentos:

- Execução local completa dos notebooks `04_decision_tree.ipynb` e `05_random_forest.ipynb` sobre a base Yeast preparada (`1.462` instâncias, `8` atributos, `10` classes).
- Execução das asserções automatizadas de integridade dos dados (`X.shape == (1462, 8)`, ausência de duplicatas e nulos) e de consistência da validação cruzada aninhada (`5` folds externos, `1` instância `ERL` por fold, `240` avaliações internas).
- Conferência direta dos arquivos CSV exportados em `results/decision_tree/` e `results/random_forest/` (`summary.csv`, `outer_results.csv`, `inner_results.csv`, `confusion_matrix.csv`, `class_report.csv` e `configuration_summary.csv`).
- Revisão manual das explicações teóricas, fórmulas, pseudocódigo e interpretações numéricas para garantir aderência aos resultados observados.

## 5. Considerações finais

A ferramenta foi utilizada como apoio para acelerar o entendimento teórico, padronizar a implementação conforme os módulos do grupo e estruturar a análise dos resultados. Todo o código foi executado e conferido localmente, e o conteúdo técnico foi revisado pelo integrante responsável.

# Declaração de Uso de Inteligência Artificial Generativa — Clara

## 1. Identificação

- **Integrante:** Clara Magalhães dos Santos.
- **Ferramentas utilizadas:** Claude (Anthropic)
- **Período de utilização:** novembro de 2026.

## 2. Finalidade da utilização

A inteligência artificial generativa foi utilizada como ferramenta de apoio nas seguintes etapas do trabalho:

- Estudo dos conceitos de classificação, tipos de atributos, análise exploratória, pré-processamento, medidas de avaliação e KNN.
- Elaboração dos prompts utilizados no desenvolvimento dos códigos.
- Desenvolvimento dos códigos de análise exploratória e pré-processamento da base Yeast.
- Definição e justificativa das decisões de pré-processamento.
- Fundamentação teórica e justificativa da escolha do KNN.
- Implementação do KNN utilizando os módulos compartilhados de preparação dos dados e avaliação dos classificadores.
- Definição e justificativa das configurações de hiperparâmetros e das estratégias de escalonamento.
- Investigação complementar da métrica de distância.
- Interpretação das métricas, matrizes de confusão e resultados experimentais.
- Resolução de erros de implementação e execução.
- Busca de referências bibliográficas e documentações técnicas.
- Revisão do notebook quanto aos requisitos do trabalho.
- Verificação da compatibilidade dos resultados com o repositório do grupo.
- Elaboração das conclusões e das referências.
- Orientação quanto à utilização do Google Colab e organização dos arquivos e dos commits no repositório.

## 3. Registro dos prompts

Durante as conversas, também foram fornecidos os slides da disciplina, o enunciado do trabalho, notebooks, arquivos de resultados e capturas de tela para análise. As solicitações abaixo foram sintetizadas.

| Etapa | Síntese das solicitações realizadas |
| --- | --- |
| Estudo | Explicar os conceitos da disciplina necessários para a análise exploratória, o pré-processamento e o KNN. |
| Análise exploratória | Gerar códigos para investigar as características da base Yeast e auxiliar na interpretação dos resultados. |
| Pré-processamento | Discutir as técnicas de preparação dos dados adequadas às características identificadas na base. |
| Fundamentação | Explicar o funcionamento do KNN com base nos slides da disciplina e justificar a escolha do algoritmo. |
| Implementação | Implementar o KNN seguindo o protocolo experimental compartilhado do grupo. |
| Hiperparâmetros | Definir e justificar os valores de k, a ponderação dos votos, o escalonamento e a métrica de distância. |
| Resultados | Interpretar as métricas, matrizes de confusão e desempenho individual das classes. |
| Depuração | Identificar e solucionar erros encontrados durante a execução dos códigos. |
| Revisão | Verificar a adequação do notebook aos requisitos do trabalho e completar as seções ausentes. |
| Integração | Verificar a consistência dos resultados com os demais classificadores e com o repositório. |
| Documentação | Elaborar as referências, a conclusão e a declaração de uso de inteligência artificial. |
| Organização | Definir o nome do notebook, a estrutura de pastas e as mensagens dos commits. |

### 3.1. Estudo do conteúdo

- Explique os conceitos de classificação supervisionada, instância, atributo, classe e separação entre treinamento e teste.
- Explique os tipos de atributos (nominal, ordinal, intervalar e racional) e como identificá-los na base.
- Explique as etapas de uma análise exploratória e as medidas de avaliação de classificadores, como acurácia, precisão, revocação e F1-score.
- Indique as fontes das afirmações apresentadas, diferenciando o conteúdo dos slides da disciplina de outras referências.

### 3.2. Análise exploratória e pré-processamento

- Gere o código para apresentar os tipos das colunas, os valores ausentes, as estatísticas descritivas, as duplicatas, a distribuição das classes, histogramas, boxplots e a matriz de correlação de Pearson, utilizando pandas e matplotlib, comentando cada linha e sem apresentar interpretações.
- Considerando os registros duplicados, o desbalanceamento, os atributos quase constantes e as faixas de valores observadas, discuta quais técnicas de pré-processamento são adequadas.

### 3.3. Fundamentação teórica e implementação do KNN

- Explique o funcionamento do KNN com base nos slides da disciplina, indicando os conteúdos obtidos de outras fontes.
- Implemente o KNN utilizando os módulos compartilhados do grupo e a validação cruzada estratificada aninhada definida no protocolo experimental.
- Comente cada linha do código e explique as funções que não foram apresentadas nas aulas.

### 3.4. Hiperparâmetros

- Proponha e justifique uma grade de hiperparâmetros para o KNN, considerando o número de vizinhos, a ponderação dos votos e diferentes estratégias de escalonamento.
- Justifique a métrica de distância utilizada e investigue se a distância Manhattan altera os resultados.

### 3.5. Análise dos resultados

- Interprete os resultados experimentais do KNN, considerando as métricas agregadas, a variabilidade entre os folds e as configurações selecionadas.
- Investigue a influência dos hiperparâmetros sobre o F1-macro utilizando os resultados da validação cruzada interna.
- Analise a matriz de confusão e identifique as classes que apresentaram maiores dificuldades de classificação.
- Relacione os resultados da classificação com as características identificadas durante a análise exploratória.

### 3.6. Revisão, integração e organização

- Identifique e explique a causa dos erros encontrados durante a execução, sugerindo possíveis correções.
- Verifique se o notebook está de acordo com os requisitos do trabalho e com o protocolo experimental do grupo, completando as seções ausentes.
- Verifique se o notebook e os resultados podem ser adicionados ao repositório do grupo.
- Sugira um nome para o notebook e mensagens de commit seguindo o padrão do repositório.
- Auxilie na elaboração da declaração de utilização de inteligência artificial generativa, considerando o modelo do grupo.

## 4. Verificação das respostas

As respostas e os códigos produzidos pelas ferramentas foram verificados por meio dos seguintes procedimentos:

- Execução dos códigos no Google Colab utilizando a base Yeast.
- Conferência do número de instâncias, da distribuição das classes, dos registros duplicados e dos valores ausentes, comparando os resultados com a documentação da base.
- Comparação das explicações com o enunciado do trabalho e com os slides das Aulas 3, 4, 5 e 10.
- Consulta às documentações oficiais do pandas, do scikit-learn, do matplotlib e do seaborn.
- Utilização de verificações automatizadas para validar a preparação dos dados e a consistência das partições experimentais.
- Comparação dos resultados do KNN com os da baseline.
- Execução da validação cruzada aninhada e avaliação de 18 configurações do KNN, além de 36 configurações na análise complementar da métrica de distância.
- Reexecução independente dos experimentos a partir dos módulos e da base do repositório, com resultados idênticos aos exportados.
- Verificação da compatibilidade dos arquivos exportados com o formato dos demais classificadores e com o notebook de avaliação comparativa.
- Revisão do notebook por uma segunda ferramenta de inteligência artificial e conferência das sugestões recebidas.
- Identificação e correção de informações incorretas fornecidas pelas ferramentas, como referências equivocadas aos slides e exigências inexistentes no enunciado.
- Conferência da correspondência entre os resultados numéricos e as interpretações apresentadas no notebook.

## 5. Considerações finais

A utilização da inteligência artificial contribuiu para a compreensão dos conceitos, o desenvolvimento dos códigos e a organização do trabalho.

Os resultados experimentais apresentados foram obtidos mediante a execução dos códigos. A responsabilidade pela compreensão dos algoritmos, pela revisão das implementações e pela interpretação dos resultados permanece com a integrante.

Este registro apresenta uma síntese retrospectiva das interações, não uma transcrição integral dos prompts originais.
