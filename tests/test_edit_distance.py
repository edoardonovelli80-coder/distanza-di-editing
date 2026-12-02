import unittest

from distanza_editing import CostiOp, applica_operazioni, distanza_editing
from main import carica_costi


class DistanzaEditingTests(unittest.TestCase):
    def setUp(self):
        self.costi = CostiOp(
            copia=0,
            sostituisci=1,
            cancella=1,
            inserisci=1,
            scambia=1,
            distruggi=5,
        )

    def test_stringhe_uguali_usano_copia(self):
        risultato = distanza_editing("abc", "abc", self.costi)

        self.assertEqual(risultato.costo, 0)
        self.assertEqual([op.nome for op in risultato.operazioni], ["COPIA"] * 3)
        self.assertEqual(applica_operazioni("abc", risultato.operazioni), "abc")

    def test_distanza_base(self):
        risultato = distanza_editing("kitten", "sitting", self.costi)

        self.assertEqual(risultato.costo, 3)
        self.assertEqual(applica_operazioni("kitten", risultato.operazioni), "sitting")

    def test_scambia(self):
        risultato = distanza_editing("ab", "ba", self.costi)

        self.assertEqual(risultato.costo, 1)
        self.assertEqual([op.nome for op in risultato.operazioni], ["SCAMBIA"])
        self.assertEqual(applica_operazioni("ab", risultato.operazioni), "ba")

    def test_distruggi(self):
        distruggi_economico = CostiOp(
            copia=0,
            sostituisci=10,
            cancella=10,
            inserisci=10,
            scambia=10,
            distruggi=1,
        )

        risultato = distanza_editing("abcdef", "abc", distruggi_economico)

        self.assertEqual(risultato.costo, 1)
        self.assertEqual(risultato.operazioni[-1].nome, "DISTRUGGI")
        self.assertEqual(applica_operazioni("abcdef", risultato.operazioni), "abc")

    def test_inserimenti_da_stringa_vuota(self):
        risultato = distanza_editing("", "abc", self.costi)

        self.assertEqual(risultato.costo, 3)
        self.assertEqual([op.nome for op in risultato.operazioni], ["INSERISCI"] * 3)
        self.assertEqual(applica_operazioni("", risultato.operazioni), "abc")

    def test_cancellazioni_verso_stringa_vuota(self):
        risultato = distanza_editing("abc", "", self.costi)

        self.assertEqual(risultato.costo, 3)
        self.assertEqual([op.nome for op in risultato.operazioni], ["CANCELLA"] * 3)
        self.assertEqual(applica_operazioni("abc", risultato.operazioni), "")

    def test_caricamento_costi_da_json(self):
        costi = carica_costi("costs/scambio_conveniente.json")

        self.assertEqual(costi.scambia, 1)
        self.assertEqual(costi.distruggi, 10)


if __name__ == "__main__":
    unittest.main()
