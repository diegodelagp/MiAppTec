import pandas as pd
from figuras import rectangulo

for index, row in df.iterrows():
	print("Fila {index}: FIGURA={row['FIGURA']}, MEDIDA1={row['MEDIDA1']}, MEDIDA2={row['MEDIDA2']}")

a = rectangulo(10,5)
print(a)
