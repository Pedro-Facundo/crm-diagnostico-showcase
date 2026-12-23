import unittest
from datetime import date

from carteira import Conta, priorizar, situacao

HOJE = date(2030, 1, 15)


class CarteiraTest(unittest.TestCase):
    def test_vencidos_primeiro_e_sem_data_no_fim(self):
        contas = [
            Conta("Conta Fictícia A"),
            Conta("Conta Fictícia B", date(2030, 2, 1)),
            Conta("Conta Fictícia C", date(2030, 1, 2)),
        ]
        nomes = [c.nome[-1] for c in priorizar(contas)]
        self.assertEqual(nomes, ["C", "B", "A"])

    def test_situacao(self):
        self.assertEqual(situacao(Conta("x", date(2030, 1, 14)), HOJE), "vencido")
        self.assertEqual(situacao(Conta("x", HOJE), HOJE), "agendado")
        self.assertEqual(situacao(Conta("x"), HOJE), "sem próxima ação")

    def test_alteracao_guarda_autor_data_e_valores(self):
        conta = Conta("x")
        conta.reagendar(HOJE, "pessoa_exemplo")
        conta.reagendar(HOJE, "pessoa_exemplo")  # sem mudança, sem registro
        self.assertEqual(len(conta.historico), 1)
        registro = conta.historico[0]
        self.assertEqual((registro.autor, registro.antes, registro.depois),
                         ("pessoa_exemplo", None, HOJE))
        self.assertIsNotNone(registro.quando.tzinfo)

    def test_alteracao_sem_autor_e_recusada(self):
        conta = Conta("x")
        with self.assertRaises(ValueError):
            conta.reagendar(HOJE, "  ")
        self.assertIsNone(conta.proxima_acao)


if __name__ == "__main__":
    unittest.main()
