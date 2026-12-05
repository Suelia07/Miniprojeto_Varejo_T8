# Mini-Projeto Avaliativo – Análise de Dados de Varejo

## 1. Objetivo

Este projeto tem como objetivo realizar uma análise exploratória de dados de uma base de varejo utilizando Python e a biblioteca Pandas.

Foram realizadas verificações de qualidade dos dados, limpeza, análise estatística, filtros e agrupamentos para identificar informações relevantes sobre clientes e produtos.

## 2. Fonte dos dados

A base utilizada foi o arquivo `Base Varejo.csv`, disponibilizado como fonte de dados para a análise.

O arquivo original está armazenado na pasta `dados/`.

## 3. Estrutura da base

A base original possui 830.000 registros e 14 colunas.

Entre as informações disponíveis estão:

- `DATA`: data registrada.
- `CO_ID`: identificador da empresa.
- `CL_ID`: identificador do cliente.
- `CL_GENERO`: gênero do cliente.
- `CL_EC`: código de estado civil.
- `CL_FHL`: campo numérico cadastral do cliente.
- `CL_SEG`: segmento do cliente.
- `PR_ID`: identificador do produto.
- `PR_CAT`: categoria do produto.
- `PR_NOME`: nome do produto.

Os significados específicos dos códigos numéricos devem ser interpretados conforme um dicionário de dados, que não acompanha a base utilizada.

## 4. Tratamento e limpeza dos dados

Foram realizadas as seguintes etapas:

- Identificação de valores ausentes.
- Verificação de linhas duplicadas.
- Verificação de textos vazios ou com espaços.
- Remoção de quatro colunas totalmente vazias.
- Padronização dos textos, removendo espaços externos e convertendo letras para maiúsculas.

Foram identificadas 96.553 linhas duplicadas. Elas foram mantidas porque não há informações suficientes para confirmar que sejam erros. Registros repetidos podem representar ocorrências legítimas de produtos em compras.

Também foram mantidos 3.650 registros classificados como `#N/D`, pois não há informação suficiente para determinar suas categorias corretas.

Após a limpeza, a base permaneceu com 830.000 registros e passou de 14 para 10 colunas.

## 5. Análises realizadas

Foram desenvolvidas análises utilizando filtros e agrupamentos:

- Filtro de produtos da categoria BEBIDAS.
- Quantidade de registros por categoria.
- Dez produtos com maior frequência de registros.
- Quantidade de clientes e produtos distintos.
- Estatística de registros associados a cada cliente.

A média foi de 830 registros por cliente, com mínimo de 300 e máximo de 1.777. Esses valores representam registros associados aos clientes, e não valores financeiros ou quantidades efetivamente vendidas.

## 6. Conclusões

- A base original possui 830.000 registros e 1.000 clientes distintos.
- Foram identificados 229 produtos e 7 categorias distintas, incluindo a classificação `#N/D`.
- A categoria ALIMENTOS apresentou a maior frequência, com 434.767 registros.
- A categoria BEBIDAS apresentou 43.299 registros e 12 produtos distintos.
- O produto PRESUNTO COZIDO apresentou a maior frequência, com 14.381 registros.
- A média de registros por cliente foi de 830.

**Recomendação:** utilizar as informações de frequência por categoria e produto para apoiar o planejamento de análises comerciais e a organização do sortimento.

**Limitação:** a base não apresenta valores de venda ou quantidades explícitas, e não possui dicionário para interpretar todos os códigos. Portanto, não é possível calcular faturamento nem confirmar o significado de todos os campos.

## 7. Como executar o projeto

1. Instale Python e a biblioteca Pandas.
2. Mantenha o arquivo original `Base Varejo.csv` dentro da pasta `dados/`.
3. Abra o terminal na pasta principal do projeto.
4. Execute:

```bash
py -m pip install pandas
py analise_varejo.py
```

O script realiza a leitura da base original, as transformações e análises e exporta o arquivo final `varejo_limpo.csv`.

## 8. Arquivos do projeto

- `analise_varejo.py`: código Python da análise.
- `dados/Base Varejo.csv`: base original.
- `varejo_limpo.csv`: base limpa e exportada.
- `README.md`: documentação do projeto.
