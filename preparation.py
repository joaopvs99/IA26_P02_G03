"""
Preparação comum dos dados para os notebooks 02, 03 e 04.

Aplica as decisões tiradas da EDA (secção 8 do 01_eda.ipynb), para que
todos os notebooks usem exatamente os mesmos dados.

Uso num notebook:

    from preparation import carregar_dados_limpos
    df = carregar_dados_limpos()
"""

import os
import pandas as pd

FICHEIRO = "portugal_listinigs.csv"
DATASET = "luvathoms/portugal-real-estate-2024"

COLUNAS = [
    "Price", "District", "Type", "EnergyCertificate", "LivingArea",
    "NumberOfBathrooms", "ConstructionYear", "Parking", "Elevator",
]


def carregar_dados_originais():
    """Lê o CSV da pasta (versão 158 do dataset, usada na EDA).
    Se não existir, descarrega a versão mais recente do Kaggle."""
    if os.path.exists(FICHEIRO):
        return pd.read_csv(FICHEIRO, low_memory=False)

    print("Aviso: portugal_listinigs.csv não encontrado. A descarregar a versão mais recente do Kaggle;")
    print("os números podem ser diferentes dos da EDA (versão 158).")
    import kagglehub
    pasta = kagglehub.dataset_download(DATASET)
    return pd.read_csv(os.path.join(pasta, FICHEIRO), low_memory=False)


def carregar_dados_limpos(mostrar_passos=True):
    """Devolve o dataset limpo, com a coluna extra PriceCategory (Baixo / Médio / Alto)."""
    df = carregar_dados_originais()
    passos = [("Dados originais", len(df))]

    # 1. Remover linhas duplicadas
    df = df.drop_duplicates()
    passos.append(("Remover duplicados", len(df)))

    # 2. Ficar só com apartamentos e moradias
    df = df[df["Type"].isin(["Apartment", "House"])]
    passos.append(("Só apartamentos e moradias", len(df)))

    # 3. Remover imóveis fora de Portugal
    df = df[df["District"] != "Z - Fora de Portugal"]
    passos.append(("Remover 'Fora de Portugal'", len(df)))

    # 4. Ficar só com as colunas escolhidas na EDA
    df = df[COLUNAS].copy()
    for coluna in ["Price", "LivingArea", "NumberOfBathrooms", "ConstructionYear", "Parking"]:
        df[coluna] = pd.to_numeric(df[coluna], errors="coerce")

    # 5. Remover linhas com valores em falta nessas colunas
    df = df.dropna()
    passos.append(("Remover valores em falta", len(df)))

    # 6. Preço realista
    df = df[(df["Price"] >= 10_000) & (df["Price"] <= 5_000_000)]
    passos.append(("Preço entre 10 000 € e 5 000 000 €", len(df)))

    # 7. Área útil realista (mínimo legal de um T0: 35 m²)
    df = df[(df["LivingArea"] >= 35) & (df["LivingArea"] <= 1000)]
    passos.append(("Área útil entre 35 e 1000 m²", len(df)))

    # 8. Número de casas de banho realista (remove os negativos e os absurdos)
    df = df[(df["NumberOfBathrooms"] >= 0) & (df["NumberOfBathrooms"] <= 10)]
    passos.append(("Casas de banho entre 0 e 10", len(df)))

    # 9. Juntar as categorias que significam "sem certificado"
    df["EnergyCertificate"] = df["EnergyCertificate"].replace(
        {"No Certificate": "NC", "Not available": "NC"}
    )

    # 10. Acertar os tipos das colunas
    df["NumberOfBathrooms"] = df["NumberOfBathrooms"].astype(int)
    df["ConstructionYear"] = df["ConstructionYear"].astype(int)
    df["Parking"] = df["Parking"].astype(int)
    df["Elevator"] = df["Elevator"].astype(str) == "True"

    # 11. Escalão de preço em três partes iguais (tercis), usado no 02 e no 04
    df["PriceCategory"] = pd.qcut(df["Price"], q=3, labels=["Baixo", "Médio", "Alto"])

    df = df.reset_index(drop=True)

    if mostrar_passos:
        print("Preparação dos dados:")
        for descricao, linhas in passos:
            print(f"  {descricao:<38} {linhas:>8,} linhas")
        print()
        print("Limites dos escalões de preço:")
        print(df.groupby("PriceCategory", observed=True)["Price"].agg(["min", "max", "count"]))

    return df