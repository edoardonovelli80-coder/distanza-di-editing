from __future__ import annotations

import argparse
import csv
import random
import string
import time

from distanza_editing import CostiOp, distanza_editing
from main import COSTI_PREDEFINITI, carica_costi


COPPIE_ESEMPIO = [
    ("casa", "cosa"),
    ("mare", "madre"),
    ("gatto", "patto"),
    ("porta", "sporta"),
    ("ramo", "roma"),
    ("ab", "ba"),
    ("algoritmo", "altruistico"),
    ("programmazione", "progettazione"),
]

LUNGHEZZE_X_PREDEFINITE = [10, 30, 60, 120, 200]
LUNGHEZZE_Y_PREDEFINITE = [20, 40, 80, 150, 300]


def stringa_casuale(lunghezza: int, alfabeto: str):
    caratteri = []

    for i in range(lunghezza):
        carattere = random.choice(alfabeto)
        caratteri.append(carattere)

    return "".join(caratteri)


def nome_costi(percorso: str | None):
    if percorso is None:
        return "predefiniti"
    nome_file = percorso.split("/")[-1]
    return nome_file.split(".")[0]


def carica_insiemi_costi(percorsi: list[str] | None):
    if not percorsi:
        return [("predefiniti", COSTI_PREDEFINITI)]

    risultato = []

    for percorso in percorsi:
        nome = nome_costi(percorso)
        costi = carica_costi(percorso)
        risultato.append((nome, costi))

    return risultato


def riga_esperimento(
    tipo: str,
    nome_insieme_costi: str,
    ripetizione: int,
    x: str,
    y: str,
    costi: CostiOp,
):
    inizio = time.perf_counter()
    risultato = distanza_editing(x, y, costi)
    tempo = time.perf_counter() - inizio
    sequenza = " | ".join(operazione.descrivi() for operazione in risultato.operazioni)

    return {
        "tipo": tipo,
        "insieme_costi": nome_insieme_costi,
        "ripetizione": ripetizione,
        "x": x,
        "y": y,
        "lunghezza_x": len(x),
        "lunghezza_y": len(y),
        "costo_minimo": risultato.costo,
        "numero_operazioni": len(risultato.operazioni),
        "tempo_secondi": tempo,
        "sequenza_operazioni": sequenza,
    }


def esegui_esperimenti(
    lunghezze_x: list[int],
    lunghezze_y: list[int],
    ripetizioni: int,
    alfabeto: str,
    insiemi_costi: list[tuple[str, CostiOp]],
    percorso_output: str,
    includi_esempi: bool,
    includi_casuali: bool,
):
    if len(lunghezze_x) != len(lunghezze_y):
        raise ValueError("lunghezze_x e lunghezze_y devono avere lo stesso numero di valori")

    righe = []

    for nome_insieme_costi, costi in insiemi_costi:
        if includi_esempi:
            for indice, (x, y) in enumerate(COPPIE_ESEMPIO, start=1):
                righe.append(
                    riga_esperimento(
                        tipo="esempio",
                        nome_insieme_costi=nome_insieme_costi,
                        ripetizione=indice,
                        x=x,
                        y=y,
                        costi=costi,
                    )
                )

        if includi_casuali:
            for lunghezza_x, lunghezza_y in zip(lunghezze_x, lunghezze_y):
                for ripetizione in range(1, ripetizioni + 1):
                    x = stringa_casuale(lunghezza_x, alfabeto)
                    y = stringa_casuale(lunghezza_y, alfabeto)
                    righe.append(
                        riga_esperimento(
                            tipo="casuale",
                            nome_insieme_costi=nome_insieme_costi,
                            ripetizione=ripetizione,
                            x=x,
                            y=y,
                            costi=costi,
                        )
                    )

    fieldnames = [
        "tipo",
        "insieme_costi",
        "ripetizione",
        "x",
        "y",
        "lunghezza_x",
        "lunghezza_y",
        "costo_minimo",
        "numero_operazioni",
        "tempo_secondi",
        "sequenza_operazioni",
    ]

    with open(percorso_output, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(righe)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--lunghezze",
        nargs="+",
        type=int,
    )
    parser.add_argument(
        "--lunghezze-x",
        nargs="+",
        type=int,
        default=LUNGHEZZE_X_PREDEFINITE,
    )
    parser.add_argument(
        "--lunghezze-y",
        nargs="+",
        type=int,
        default=LUNGHEZZE_Y_PREDEFINITE,
    )
    parser.add_argument("--ripetizioni", type=int, default=5)
    parser.add_argument("--alfabeto", default=string.ascii_lowercase)
    parser.add_argument("--output", default="risultati.csv")
    parser.add_argument(
        "--costi",
        nargs="*",
        
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=0,
        
    )
    parser.add_argument(
        "--solo-esempi",
        action="store_true",
        
    )
    parser.add_argument(
        "--solo-casuali",
        action="store_true",
        
    )
    return parser.parse_args()


def main():
    args = parse_args()
    random.seed(args.seed)

    includi_esempi = not args.solo_casuali
    includi_casuali = not args.solo_esempi
    lunghezze_x = args.lunghezze if args.lunghezze is not None else args.lunghezze_x
    lunghezze_y = args.lunghezze if args.lunghezze is not None else args.lunghezze_y

    esegui_esperimenti(
        lunghezze_x=lunghezze_x,
        lunghezze_y=lunghezze_y,
        ripetizioni=args.ripetizioni,
        alfabeto=args.alfabeto,
        insiemi_costi=carica_insiemi_costi(args.costi),
        percorso_output=args.output,
        includi_esempi=includi_esempi,
        includi_casuali=includi_casuali,
    )
    print(f"Risultati salvati in {args.output}")


if __name__ == "__main__":
    main()
