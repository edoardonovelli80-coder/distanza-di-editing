from __future__ import annotations

import argparse
import json

from distanza_editing import CostiOp, distanza_editing


COSTI_PREDEFINITI = CostiOp(
    copia=0,
    sostituisci=1,
    cancella=1,
    inserisci=1,
    scambia=1,
    distruggi=5,
)


def carica_costi(path: str | None):
    if path is None:
        return COSTI_PREDEFINITI

    with open(path, "r") as file:
        dizionario = json.load(file)
        return CostiOp(
            copia=float(dizionario["copia"]),
            sostituisci=float(dizionario["sostituisci"]),
            cancella=float(dizionario["cancella"]),
            inserisci=float(dizionario["inserisci"]),
            scambia=float(dizionario["scambia"]),
            distruggi=float(dizionario["distruggi"]),
        )


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--x", required=True)
    parser.add_argument("--y", required=True)
    parser.add_argument("--costs")
    parser.add_argument("--show-matrix", action="store_true")
    return parser.parse_args()


def print_matrix(m, x, y):
    headers = [" "] + ["_"] + list(y)
    print("\nMatrice m:")
    print("\t".join(headers))

    for i, row in enumerate(m):
        label = "_" if i == 0 else x[i - 1]
        values = [format_number(value) for value in row]
        print("\t".join([label] + values))


def format_number(value: float):
    return str(int(value)) if float(value).is_integer() else str(value)


def main():
    args = parse_args()
    costi = carica_costi(args.costs)
    result = distanza_editing(args.x, args.y, costi)

    print(f"Costo minimo: {format_number(result.costo)}")
    print("\nSequenza ottima:")
    for index, operazione in enumerate(result.operazioni, start=1):
        print(f"{index}. {operazione.descrivi()}")

    if args.show_matrix:
        print_matrix(result.m, args.x, args.y)


if __name__ == "__main__":
    main()
