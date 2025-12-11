import pandas as pd

from tkinter import Tk
from tkinter.filedialog import askdirectory, askopenfilename

Tk().withdraw()
sciezka = askopenfilename()

pliczek = pd.read_excel(sciezka)
nazwy_kolumn = list(pliczek.columns.values)
iloscPlikow = int(pliczek.shape[0] / 500 + 1)
folder = askdirectory()
for i in range(iloscPlikow):
    sub_df = pliczek.iloc[(i*500):((i+1)*500)]
    sub_df.to_excel(f"{folder}/output_{i}.xlsx")