from os.path import sep

import pandas as pd

ruta = r"C:\Users\diana.salazar\Documents\investigacion\Geodesia+IA\Geioide_con_PINN\Colombia_geoid_PINN\pruebas_expansion_eigen\eigen_1080.txt"

df = pd.read_csv(
    ruta,
    sep=r"\s+",
    header=None,
    names=["latitud", "longitud", "Anomalia_altura"]
)
df.to_csv(ruta,sep="\t", index=False)
print(df.head())
