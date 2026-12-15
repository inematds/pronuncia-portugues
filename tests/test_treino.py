import json
import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "kit"))
import treino  # noqa: E402


class TesteTreino(unittest.TestCase):
    def test_dados_consistentes(self):
        dados = json.loads((RAIZ / "kit" / "palavras.json").read_text(encoding="utf-8"))
        for nome, s in dados.items():
            for item in s["itens"]:
                self.assertIn(item["resposta"], s["opcoes"], f"{nome}: {item['palavra']}")

    def test_conferir_certa_errada_e_outra_escrita(self):
        item = {"palavra": "caixa", "resposta": "1", "nota": ""}
        self.assertTrue(treino.conferir(item, "1"))      # certa
        self.assertFalse(treino.conferir(item, "2"))     # errada
        self.assertTrue(treino.conferir(item, " 1 "))    # certa escrita de outro jeito
        self.assertFalse(treino.conferir(item, ""))      # vazia

    def test_atalho_do_som_vale_como_resposta(self):
        s = treino.carregar("x")
        caixa = {"palavra": "caixa", "resposta": "1", "nota": ""}
        self.assertTrue(treino.conferir(caixa, "ch", s["atalhos"]))    # certa, escrita pelo som
        self.assertTrue(treino.conferir(caixa, " CH ", s["atalhos"]))  # certa, outra escrita
        self.assertFalse(treino.conferir(caixa, "cs", s["atalhos"]))   # errada, pelo som
        brasil = {"palavra": "Brasil", "resposta": "2", "nota": ""}
        self.assertTrue(treino.conferir(brasil, "u", treino.carregar("l")["atalhos"]))

    def test_casos_conhecidos_do_x(self):
        itens = {i["palavra"]: i["resposta"] for i in treino.carregar("x")["itens"]}
        self.assertEqual(itens["caixa"], "1")
        self.assertEqual(itens["táxi"], "2")
        self.assertEqual(itens["exame"], "3")
        self.assertEqual(itens["próximo"], "4")
        self.assertEqual(itens["trouxe"], "4")  # exceção da regra do ditongo

    def test_rodada_completa_com_gabarito(self):
        s = treino.carregar("x")
        respostas = {i["palavra"].upper(): i["resposta"] for i in s["itens"]}
        saidas = []

        def entrada(prompt):
            palavra = prompt.strip().split(" ->")[0]
            return respostas[palavra]

        certas, erros = treino.rodar("x", n=16, seed=1, entrada=entrada, saida=saidas.append)
        self.assertEqual((certas, erros), (16, []))

    def test_rodada_com_erros_lista_revisao(self):
        certas, erros = treino.rodar("l", n=4, seed=1, entrada=lambda p: "9", saida=lambda *a: None)
        self.assertEqual(certas, 0)
        self.assertEqual(len(erros), 4)

    def test_situacao_desconhecida_sai_com_2(self):
        r = subprocess.run([sys.executable, str(RAIZ / "kit" / "treino.py"), "zzz"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
