import pandas as pd


def limpar_dados_nulos(df: pd.DataFrame, colunas: list) -> pd.DataFrame:
    """
    Remove as linhas que contêm valores nulos nas colunas especificadas.
    """
    return df.dropna(subset=colunas)


def normalizar_coluna_texto(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """
    Converte todo o texto de uma coluna para minúsculas e remove espaços extras.
    """
    df[coluna] = df[coluna].astype(str).str.lower().str.strip()
    return df
