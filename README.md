# IA26_P02_G03 - Inteligência Artificial - Projeto 02 (2026/2027)

**Análise do mercado imobiliário português**

## Grupo 03

| Nome | Número |
| :--- | :--- |
| João Soares | 26593 |
| Edgar Casal | 31026 |
| João Machado | 31510 |
| Rafael Soares | 24869 |

## Dataset

[Portugal Real Estate 2024](https://www.kaggle.com/datasets/luvathoms/portugal-real-estate-2024) (Kaggle) - 196 114 anúncios de imóveis em Portugal, 23 colunas.

## Notebooks

| Notebook | Conteúdo | Estado |
| :--- | :--- | :--- |
| `00_projeto02.ipynb` | Introdução, objetivos, resultados e conclusões do projeto | Concluído |
| `01_eda.ipynb` | Análise exploratória dos dados | Concluído |
| `preparation.py` | Limpeza de dados comum aos notebooks 02–04 | Concluído |
| `02_classify.ipynb` | Classificação do escalão de preço com árvore de decisão (accuracy de 70,4%) | Concluído |
| `03_clusters.ipynb` | Segmentação de imóveis com K-Means (3 segmentos) | Concluído |
| `04_assoc_rules.ipynb` | Regras de associação com Apriori (341 regras) | Concluído |

## Objetivos de negócio

- **Classificação:** prever se um imóvel está no escalão de preço Baixo, Médio ou Alto a partir das suas características. Critério de sucesso: accuracy ≥ 70%.
- **Clustering:** dividir o mercado em segmentos de imóveis semelhantes para identificar públicos-alvo e imóveis comparáveis.
- **Regras de associação:** descobrir que características aparecem juntas e quais estão associadas a preços altos ou baixos.

A descrição completa está no `00_projeto02.ipynb`.

## Como correr

Abrir os notebooks no Google Colab ou no Jupyter e executar todas as células. O dataset (versão 158) está incluído no repositório como `portugal_listinigs.csv`. Se o ficheiro não estiver na pasta, é descarregada do Kaggle a versão mais recente, com `kagglehub`.

Os notebooks 02, 03 e 04 usam o ficheiro `preparation.py`, que tem de estar na mesma pasta. No Google Colab, é preciso carregá-lo primeiro (ícone de pasta → *Upload*).