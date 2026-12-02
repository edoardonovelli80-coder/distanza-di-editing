import numpy as np


class CostiOp:
    def __init__(
        self,
        copia: float,
        sostituisci: float,
        cancella: float,
        inserisci: float,
        scambia: float,
        distruggi: float,
    ):
        self.copia = copia
        self.sostituisci = sostituisci
        self.cancella = cancella
        self.inserisci = inserisci
        self.scambia = scambia
        self.distruggi = distruggi


class Scelta:
    def __init__(self, nome: str, precedente_i: int, precedente_j: int):
        self.nome = nome
        self.precedente_i = precedente_i
        self.precedente_j = precedente_j


class Operazione:
    def __init__(self, nome: str, sorgente: str = "", destinazione: str = ""):
        self.nome = nome
        self.sorgente = sorgente
        self.destinazione = destinazione

    def descrivi(self):
        if self.nome == "COPIA":
            return f"COPIA '{self.sorgente}'"
        if self.nome == "SOSTITUISCI":
            return f"SOSTITUISCI '{self.sorgente}' con '{self.destinazione}'"
        if self.nome == "CANCELLA":
            return f"CANCELLA '{self.sorgente}'"
        if self.nome == "INSERISCI":
            return f"INSERISCI '{self.destinazione}'"
        if self.nome == "SCAMBIA":
            return f"SCAMBIA '{self.sorgente}' ottenendo '{self.destinazione}'"
        if self.nome == "DISTRUGGI":
            return f"DISTRUGGI '{self.sorgente}'"
        raise ValueError(f"Operazione sconosciuta: {self.nome}")


class RisultatoDistanza:
    def __init__(
        self,
        costo: float,
        operazioni: list[Operazione],
        m: np.ndarray,
        s: np.ndarray,
    ):
        self.costo = costo
        self.operazioni = operazioni
        self.m = m
        self.s = s


def distanza_editing(x: str, y: str, costi: CostiOp):
    lunghezza_stringa_x = len(x)
    lunghezza_stringa_y = len(y)
    m = np.full((lunghezza_stringa_x + 1, lunghezza_stringa_y + 1), np.inf)
    s = np.full((lunghezza_stringa_x + 1, lunghezza_stringa_y + 1), None, dtype=object)

    m[0][0] = 0
    for i in range(1, lunghezza_stringa_x + 1):
        m[i, 0] = i * costi.cancella
        s[i, 0] = Scelta("CANCELLA", i - 1, 0)

    for j in range(1, lunghezza_stringa_y + 1):
        m[0, j] = j * costi.inserisci
        s[0, j] = Scelta("INSERISCI", 0, j - 1)

    for i in range(1, lunghezza_stringa_x + 1):
        for j in range(1, lunghezza_stringa_y + 1):
            candidati: list[tuple[float, Scelta]] = []

            if x[i - 1] == y[j - 1]:
                candidati.append(
                    (m[i - 1, j - 1] + costi.copia, Scelta("COPIA", i - 1, j - 1))
                )
            else:
                candidati.append(
                    (
                        m[i - 1, j - 1] + costi.sostituisci,
                        Scelta("SOSTITUISCI", i - 1, j - 1),
                    )
                )

            candidati.append(
                (m[i - 1, j] + costi.cancella, Scelta("CANCELLA", i - 1, j))
            )

            candidati.append(
                (m[i, j - 1] + costi.inserisci, Scelta("INSERISCI", i, j - 1))
            )

            if (
                i >= 2
                and j >= 2
                and x[i - 2] == y[j - 1]
                and x[i - 1] == y[j - 2]
            ):
                candidati.append(
                    (
                        m[i - 2, j - 2] + costi.scambia,
                        Scelta("SCAMBIA", i - 2, j - 2),
                    )
                )

            def prendi_costo(candidato):
                return candidato[0]

            costo_migliore, scelta_migliore = min(candidati, key=prendi_costo)
            m[i, j] = costo_migliore
            s[i, j] = scelta_migliore

    for k in range(lunghezza_stringa_x):
        costo_candidato = m[k, lunghezza_stringa_y] + costi.distruggi

        if costo_candidato < m[lunghezza_stringa_x, lunghezza_stringa_y]:
            m[lunghezza_stringa_x, lunghezza_stringa_y] = costo_candidato
            s[lunghezza_stringa_x, lunghezza_stringa_y] = Scelta(
                "DISTRUGGI", k, lunghezza_stringa_y
            )

    operazioni = ricostruisci_operazioni(x, y, s)
    return RisultatoDistanza(m[lunghezza_stringa_x, lunghezza_stringa_y], operazioni, m, s)


def ricostruisci_operazioni(x: str, y: str, s):
    i = len(x)
    j = len(y)
    operazioni: list[Operazione] = []

    while i > 0 or j > 0:
        scelta = s[i, j]

        if scelta is None:
            raise ValueError(f"Scelta mancante nella posizione ({i}, {j})")

        if scelta.nome == "COPIA":
            operazioni.append(
                Operazione("COPIA", sorgente=x[i - 1], destinazione=y[j - 1])
            )
        elif scelta.nome == "SOSTITUISCI":
            operazioni.append(
                Operazione("SOSTITUISCI", sorgente=x[i - 1], destinazione=y[j - 1])
            )
        elif scelta.nome == "CANCELLA":
            operazioni.append(Operazione("CANCELLA", sorgente=x[i - 1]))
        elif scelta.nome == "INSERISCI":
            operazioni.append(Operazione("INSERISCI", destinazione=y[j - 1]))
        elif scelta.nome == "SCAMBIA":
            operazioni.append(
                Operazione(
                    "SCAMBIA",
                    sorgente=x[i - 2:i],
                    destinazione=y[j - 2:j],
                )
            )
        elif scelta.nome == "DISTRUGGI":
            operazioni.append(
                Operazione("DISTRUGGI", sorgente=x[scelta.precedente_i:i])
            )
        else:
            raise ValueError(f"Operazione sconosciuta: {scelta.nome}")

        i, j = scelta.precedente_i, scelta.precedente_j

    operazioni.reverse()
    return operazioni


def applica_operazioni(x: str, operazioni: list[Operazione]):
    i = 0
    z: list[str] = []

    for operazione in operazioni:
        if operazione.nome == "COPIA":
            if i >= len(x) or x[i] != operazione.sorgente:
                raise ValueError("Operazione COPIA non compatibile con l'input")
            z.append(x[i])
            i += 1
        elif operazione.nome == "SOSTITUISCI":
            if i >= len(x) or x[i] != operazione.sorgente:
                raise ValueError("Operazione SOSTITUISCI non compatibile con l'input")
            z.append(operazione.destinazione)
            i += 1
        elif operazione.nome == "CANCELLA":
            if i >= len(x) or x[i] != operazione.sorgente:
                raise ValueError("Operazione CANCELLA non compatibile con l'input")
            i += 1
        elif operazione.nome == "INSERISCI":
            z.append(operazione.destinazione)
        elif operazione.nome == "SCAMBIA":
            if x[i : i + 2] != operazione.sorgente:
                raise ValueError("Operazione SCAMBIA non compatibile con l'input")
            z.extend(reversed(x[i : i + 2]))
            i += 2
        elif operazione.nome == "DISTRUGGI":
            if x[i:] != operazione.sorgente:
                raise ValueError("Operazione DISTRUGGI non compatibile con l'input")
            i = len(x)
        else:
            raise ValueError(f"Operazione sconosciuta: {operazione.nome}")

    if i != len(x):
        raise ValueError("La sequenza di operazioni non consuma tutto l'input")

    return "".join(z)
