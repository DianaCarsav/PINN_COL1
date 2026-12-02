import pandas as pd
def cargue_DFs(
    ruta
):
    return pd.read_csv(ruta,sep="\t")
def resta(ruta1,ruta2,ruta_resta):
    df1=cargue_DFs(ruta1)
    df2=cargue_DFs(ruta2)
    df1["anomalia2"]=df2.Anomalia_altura
    df1["anomalia1081_2190"]=df1.Anomalia_altura-df2.Anomalia_altura
    df1.to_csv(ruta_resta,sep="\t",index=False)

resta(
    r"C:\Users\diana.salazar\Documents\investigacion\Geodesia+IA\Geioide_con_PINN\Colombia_geoid_PINN\pruebas_expansion_eigen\eigen_2190_AH.txt",
    r"C:\Users\diana.salazar\Documents\investigacion\Geodesia+IA\Geioide_con_PINN\Colombia_geoid_PINN\pruebas_expansion_eigen\eigen_1080.txt",
    r"C:\Users\diana.salazar\Documents\investigacion\Geodesia+IA\Geioide_con_PINN\Colombia_geoid_PINN\pruebas_expansion_eigen\resta_2190_1080.txt")
