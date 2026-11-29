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
