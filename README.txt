Tesina: distanza di editing
============================

Questo progetto implementa un algoritmo di programmazione dinamica per calcolare
la distanza di editing tra due stringhe.

Il programma trasforma la prima stringa, indicata con x, nella seconda stringa,
indicata con y. Non calcola automaticamente anche la trasformazione inversa.

Operazioni considerate:
- COPIA
- SOSTITUISCI
- CANCELLA
- INSERISCI
- SCAMBIA
- DISTRUGGI

Per ogni operazione è possibile definire un costo. L'algoritmo calcola il costo
minimo della trasformazione e ricostruisce una sequenza ottima di operazioni.


Struttura del progetto
----------------------

- distanza_editing.py
  Contiene l'algoritmo principale, le classi CostiOp, Scelta, Operazione e
  RisultatoDistanza, la ricostruzione della soluzione e una funzione di verifica.

- main.py
  Permette di eseguire il calcolo da terminale su una singola coppia di stringhe.
  Puo' anche stampare la matrice dei costi.

- esperimenti.py
  Esegue esperimenti su coppie di esempio e su stringhe casuali. I risultati
  vengono salvati in un file CSV, apribile anche con Excel.

- costs/
  Contiene file JSON con diversi insiemi di costi.

- tests/
  Contiene i test automatici del progetto.

- requirements.txt
  Contiene le dipendenze esterne da installare.


Installazione
-------------

Da terminale, entrare nella cartella del progetto e installare le dipendenze:

pip install -r requirements.txt

La dipendenza esterna principale è NumPy, usata per rappresentare le matrici
della programmazione dinamica.


Esecuzione base
---------------

Esempio con costi predefiniti:

python3 main.py --x casa --y cosa

Esempio mostrando anche la matrice m dei costi:

python3 main.py --x ab --y ac --show-matrix

Esempio usando un file JSON di costi:

python3 main.py --x ab --y ba --costs costs/scambio_conveniente.json


Argomenti di main.py
--------------------

--x
  Stringa di partenza. E' obbligatoria.

--y
  Stringa di arrivo. E' obbligatoria.

--costs
  File JSON opzionale da cui leggere i costi. Se non viene indicato, vengono
  usati i costi predefiniti.

--show-matrix
  Opzione booleana. Se presente, stampa anche la matrice m.


Esperimenti
-----------

Per eseguire gli esperimenti con impostazioni predefinite:

python3 esperimenti.py

Se non si specifica altro, vengono eseguiti sia gli esempi fissi sia gli
esperimenti su stringhe casuali.

Per eseguire solo gli esempi fissi:

python3 esperimenti.py --solo-esempi

Per eseguire solo gli esperimenti casuali:

python3 esperimenti.py --solo-casuali

Per scegliere le stesse lunghezze per entrambe le stringhe casuali:

python3 esperimenti.py --lunghezze 10 20 50 100

Per scegliere separatamente le lunghezze della stringa x e della stringa y:

python3 esperimenti.py --lunghezze-x 10 30 60 120 200 --lunghezze-y 20 40 80 150 300

Per scegliere il numero di ripetizioni:

python3 esperimenti.py --ripetizioni 10

Per usare piu' insiemi di costi:

python3 esperimenti.py --costi costs/standard.json costs/scambio_conveniente.json

Per scegliere il file CSV di output:

python3 esperimenti.py --output risultati.csv

Per cambiare il seed della generazione casuale:

python3 esperimenti.py --seed 42

Il seed serve a rendere ripetibili gli esperimenti: usando lo stesso seed, le
stringhe casuali generate saranno sempre le stesse.


File CSV
--------

CSV significa Comma-Separated Values. È un formato testuale tabellare, apribile
anche con Excel.

Ogni riga del CSV rappresenta un esperimento. Le colonne principali sono:

- tipo
- insieme_costi
- ripetizione
- x
- y
- lunghezza_x
- lunghezza_y
- costo_minimo
- numero_operazioni
- tempo_secondi
- sequenza_operazioni


Test
----

Per eseguire i test automatici:

python3 -m unittest discover -v

I test verificano casi con stringhe uguali, sostituzione, inserimento,
cancellazione, scambio, distruzione e caricamento dei costi da JSON.


Formato dei file JSON dei costi
-------------------------------

Ogni file nella cartella costs/ deve contenere questi campi:

- copia
- sostituisci
- cancella
- inserisci
- scambia
- distruggi

Esempio:

{
    "copia": 0,
    "sostituisci": 1,
    "cancella": 1,
    "inserisci": 1,
    "scambia": 1,
    "distruggi": 5
}


Note implementative
-------------------
Le classi del progetto usano costruttori __init__ scritti manualmente. Non viene
usato dataclass.
