import unittest
import pandas as pd
from src.processamento import limpar_dados_nulos, normalizar_coluna_texto


class TestProcessamento(unittest.TestCase):

    def setUp(self):
        # Criação de um DataFrame fictício para uso nos testes
        self.df_exemplo = pd.DataFrame(
            {
                "nome": [" Ana ", "carlos", "  BEATRIZ", None],
                "idade": [25, None, 30, 22],
            }
        )

    def test_limpar_dados_nulos(self):
        df_limpo = limpar_dados_nulos(self.df_exemplo, colunas=["idade"])
        self.assertEqual(len(df_limpo), 3)
        self.assertFalse(df_limpo["idade"].isnull().any())

    def test_normalizar_coluna_texto(self):
        # Primeiro, remove os nulos da coluna para simplificar a normalização ou permite operar com None
        df_valido = self.df_exemplo.dropna(subset=["nome"]).copy()
        df_normalizado = normalizar_coluna_texto(df_valido, "nome")
        nomes_esperados = ["ana", "carlos", "beatriz"]
        self.assertListEqual(df_normalizado["nome"].tolist(), nomes_esperados)


if __name__ == "__main__":
    unittest.main()
