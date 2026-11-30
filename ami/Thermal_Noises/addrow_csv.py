# -*- coding: utf-8 -*-
"""
Acrescenta colunas aos catálogos dos aglomerados

Adiciona a cada linha dos CSVs (um por aglomerado) o tempo de integração e o número de
antenas, usados no cálculo do ruído térmico.

Rodar com Python 3: python addrow_csv.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import numpy as np
import csv
import glob
import os

# files = ['A119-LA-161018.csv','A262-LA-160826.csv','A376-LA-160525.csv','A399-LA-161018.csv','A426-LA-160806.csv','A569-LA-160813.csv','A754-LA-161109.csv','A779-LA-160429.csv','A1314-LA-160517.csv','A2247-LA-160322.csv']
files = ["A119-SA-161018.csv"]


myfile1 = "A119-LA-161018.csv"
newfile1 = "A119-LA-161018-out.csv"


with open(myfile1, "r") as csvinput:
    with open(newfile1, "w") as csvoutput:
        writer = csv.writer(csvoutput)
        for row in csv.reader(csvinput):
            writer.writerow(row + ["28420.7", "19"])


myfile2 = "A262-LA-160827.csv"
newfile2 = "A262-LA-160827-out.csv"


with open(myfile2, "r") as csvinput:
    with open(newfile2, "w") as csvoutput:
        writer = csv.writer(csvoutput)
        for row in csv.reader(csvinput):
            writer.writerow(row + ["10375.8", "21.6"])

myfile3 = "A376-LA-160525.csv"
newfile3 = "A376-LA-160525-out.csv"


with open(myfile3, "r") as csvinput:
    with open(newfile3, "w") as csvoutput:
        writer = csv.writer(csvoutput)
        for row in csv.reader(csvinput):
            writer.writerow(row + ["15999.6", "39.1"])


myfile4 = "A399-LA-160622.csv"
newfile4 = "A399-LA-160622-out.csv"


with open(myfile4, "r") as csvinput:
    with open(newfile4, "w") as csvoutput:
        writer = csv.writer(csvoutput)
        for row in csv.reader(csvinput):
            writer.writerow(row + ["21359.7", "17.6"])


myfile5 = "A426-LA-160806.csv"
newfile5 = "A426-LA-160806-out.csv"


with open(myfile5, "r") as csvinput:
    with open(newfile5, "w") as csvoutput:
        writer = csv.writer(csvoutput)
        for row in csv.reader(csvinput):
            writer.writerow(row + ["14118.4", "42.3"])


myfile6 = "A569-LA-160813.csv"
newfile6 = "A569-LA-160813-out.csv"


with open(myfile6, "r") as csvinput:
    with open(newfile6, "w") as csvoutput:
        writer = csv.writer(csvoutput)
        for row in csv.reader(csvinput):
            writer.writerow(row + ["17400.6", "29.5"])


myfile7 = "A754-LA-161109.csv"
newfile7 = "A754-LA-161109-out.csv"


with open(myfile7, "r") as csvinput:
    with open(newfile7, "w") as csvoutput:
        writer = csv.writer(csvoutput)
        for row in csv.reader(csvinput):
            writer.writerow(row + ["19504.3", "23.2"])


myfile8 = "A779-LA-160429.csv"
newfile8 = "A779-LA-160429-out.csv"


with open(myfile8, "r") as csvinput:
    with open(newfile8, "w") as csvoutput:
        writer = csv.writer(csvoutput)
        for row in csv.reader(csvinput):
            writer.writerow(row + ["29198.9", "18.3"])


myfile9 = "A1314-LA-160517.csv"
newfile9 = "A1314-LA-160517-out.csv"


with open(myfile9, "r") as csvinput:
    with open(newfile9, "w") as csvoutput:
        writer = csv.writer(csvoutput)
        for row in csv.reader(csvinput):
            writer.writerow(row + ["20582.3", "19.7"])


myfile10 = "A2247-LA-160429.csv"
newfile10 = "A2247-LA-160429-out.csv"


with open(myfile10, "r") as csvinput:
    with open(newfile10, "w") as csvoutput:
        writer = csv.writer(csvoutput)
        for row in csv.reader(csvinput):
            writer.writerow(row + ["32149.5", "30.3"])
