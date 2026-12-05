
import pandas as pd

# ==================================================
# MINI-PROJETO - ANÁLISE DE DADOS DE VAREJO
# Turma: T8
# ==================================================

# 1. Leitura da base de dados
df = pd.read_csv("dados/Base Varejo.csv", sep=";")

# 2. Primeiras linhas
print("PRIMEIRAS LINHAS DA BASE:")
print(df.head())

# 3. Quantidade de registros e colunas
print("\nDIMENSÃO DA BASE:")
print(df.shape)

# 4. Nomes das colunas
print("\nNOMES DAS COLUNAS:")
print(df.columns.tolist())

# 5. Tipos de dados
print("\nTIPOS DE DADOS:")
print(df.dtypes)

# 6. Verificação de valores ausentes
print("\nVALORES AUSENTES POR COLUNA:")
print(df.isnull().sum())

# 7. Verificação de linhas duplicadas
print("\nLINHAS DUPLICADAS:")
print(df.duplicated().sum())

# 8. Verificação de textos vazios ou com espaços
colunas_texto = ["CL_GENERO", "CL_SEG", "PR_CAT", "PR_NOME"]

print("\nTEXTOS VAZIOS OU COM APENAS ESPAÇOS:")
for coluna in colunas_texto:
    vazios = df[coluna].astype("string").str.strip().eq("").sum()
    print(f"{coluna}: {vazios}")

# 9. Verificação de espaços no início ou final
print("\nTEXTOS COM ESPAÇOS NO INÍCIO OU FINAL:")
for coluna in colunas_texto:
    espacos = df[coluna].astype("string").str.contains(
        r"^\s|\s$", na=False
    ).sum()
    print(f"{coluna}: {espacos}")

# 10. Análise das duplicatas
print("\nEXEMPLOS DE LINHAS DUPLICADAS:")
print(
    df[df.duplicated(keep=False)][
        ["DATA", "CO_ID", "CL_ID", "PR_ID", "PR_NOME"]
    ].head(10)
)

# 11. Quantidade de produtos diferentes
print("\nQUANTIDADE DE PRODUTOS DIFERENTES:")
print(df["PR_ID"].nunique())

# 12. Investigação dos campos numéricos
print("\nVALORES DO CAMPO CL_EC:")
print(df["CL_EC"].value_counts().sort_index())

print("\nVALORES DO CAMPO CL_FHL:")
print(df["CL_FHL"].value_counts().sort_index())

# 13. Investigar repetições de produtos
colunas_compra = ["DATA", "CO_ID", "CL_ID", "PR_ID"]

print("\nREPETIÇÕES POR DATA, EMPRESA, CLIENTE E PRODUTO:")
print(df.duplicated(subset=colunas_compra).sum())

# 14. Quantidade de combinações de data, empresa e cliente
print("\nCOMPRAS IDENTIFICADAS POR DATA, EMPRESA E CLIENTE:")
compras_identificadas = df[
    ["DATA", "CO_ID", "CL_ID"]
].drop_duplicates()

print(len(compras_identificadas))

# 15. Função para limpar a base de dados
def limpar_base(dados):
    base = dados.copy()

    # Remover colunas totalmente vazias
    colunas_vazias = [
        coluna for coluna in base.columns
        if base[coluna].isna().all()
    ]

    base = base.drop(columns=colunas_vazias)

    # Padronizar os textos
    colunas_texto = ["CL_GENERO", "CL_SEG", "PR_CAT", "PR_NOME"]

    for coluna in colunas_texto:
        base[coluna] = (
            base[coluna]
            .astype("string")
            .str.strip()
            .str.upper()
        )

    return base


# 16. Aplicar a limpeza
df_limpo = limpar_base(df)

print("\nRESULTADO DA LIMPEZA:")
print("Linhas antes:", len(df))
print("Linhas depois:", len(df_limpo))
print("Colunas antes:", len(df.columns))
print("Colunas depois:", len(df_limpo.columns))

print("\nEXEMPLOS DE NOMES DE PRODUTOS PADRONIZADOS:")
print(df_limpo["PR_NOME"].head(10))

# 17. Função para resumir a base
def resumir_base(dados):
    resumo = {
        "Total de registros": len(dados),
        "Clientes distintos": dados["CL_ID"].nunique(),
        "Produtos distintos": dados["PR_ID"].nunique(),
        "Categorias distintas": dados["PR_CAT"].nunique(),
        "Compras identificadas": dados[
            ["DATA", "CO_ID", "CL_ID"]
        ].drop_duplicates().shape[0]
    }

    return resumo


# 18. Exibir o resumo
print("\nRESUMO DA BASE LIMPA:")
resultado = resumir_base(df_limpo)

for indicador, valor in resultado.items():
    print(f"{indicador}: {valor}")

# 19. Filtro: produtos da categoria BEBIDAS
bebidas = df_limpo[df_limpo["PR_CAT"] == "BEBIDAS"]

print("\nFILTRO - CATEGORIA BEBIDAS:")
print("Quantidade de registros:", len(bebidas))
print("Produtos diferentes:", bebidas["PR_ID"].nunique())

# 20. Agrupamento 1: registros por categoria
print("\nREGISTROS POR CATEGORIA:")
por_categoria = (
    df_limpo.groupby("PR_CAT")
    .size()
    .sort_values(ascending=False)
)

print(por_categoria)

# 21. Agrupamento 2: produtos mais frequentes
print("\n10 PRODUTOS COM MAIS REGISTROS:")
por_produto = (
    df_limpo.groupby("PR_NOME")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

print(por_produto)

# 22. Estatística básica: registros por cliente
registros_cliente = df_limpo.groupby("CL_ID").size()

print("\nESTATÍSTICA DE REGISTROS POR CLIENTE:")
print("Quantidade de clientes:", registros_cliente.count())
print("Média de registros por cliente:", round(registros_cliente.mean(), 2))
print("Mínimo de registros:", registros_cliente.min())
print("Máximo de registros:", registros_cliente.max())

# 23. Exportar a base limpa
df_limpo.to_csv(
    "varejo_limpo.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nEXPORTAÇÃO CONCLUÍDA!")
print("Arquivo salvo como varejo_limpo.csv")
print("Total de linhas exportadas:", len(df_limpo))
print("Total de colunas exportadas:", len(df_limpo.columns))
