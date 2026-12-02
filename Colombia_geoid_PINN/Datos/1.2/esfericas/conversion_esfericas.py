import pandas as pd
import numpy as np
import os

# ============================================================
# 1. ARCHIVO DE ENTRADA
# ============================================================

archivo_entrada = (
    r"C:\Users\diana.salazar\Documents\investigacion\Geodesia+IA\Geioide_con_PINN\Colombia_geoid_PINN\Datos\Datos_terrestres_10032026.txt"
)

# ============================================================
# 2. DIRECTORIO DE SALIDA
# ============================================================

directorio_salida = (
    r"C:\Users\diana.salazar\Documents\investigacion"
    r"\Geodesia+IA\Geioide_con_PINN\Colombia_geoid_PINN"
    r"\Datos\1.2\esfericas"
)

os.makedirs(directorio_salida, exist_ok=True)

archivo_salida = os.path.join(
    directorio_salida,
    #"Datos_DTU21Gra_esfericas.txt"
    "Datos_terrestres_10032026_esfericas.txt"
)

# ============================================================
# 3. LEER DATOS
# ============================================================

df = pd.read_csv(
    archivo_entrada,
    sep="\t"
)

# ============================================================
# 4. COORDENADAS GEODÉSICAS
# ============================================================

lat = df["Lat_Magna"].astype(float)   # latitud geodésica [grados]
lon = df["Long_Magna"].astype(float)   # longitud [grados]
h   = df["altura"].astype(float)     # altura elipsoidal [m]

# Convertir grados a radianes
lat_rad = np.radians(lat)
lon_rad = np.radians(lon)

# ============================================================
# 5. PARÁMETROS DEL ELIPSOIDE WGS84
# ============================================================

# Semieje mayor [m]
a = 6378137.0

# Achatamiento
f = 1 / 298.257223563

# Primera excentricidad al cuadrado
e2 = f * (2 - f)

# ============================================================
# 6. GEODÉSICAS -> CARTESIANAS GEOCÉNTRICAS
# ============================================================

# Radio de curvatura del primer vertical
N = a / np.sqrt(
    1 - e2 * np.sin(lat_rad)**2
)

# Coordenadas cartesianas geocéntricas [m]
X = (N + h) * np.cos(lat_rad) * np.cos(lon_rad)

Y = (N + h) * np.cos(lat_rad) * np.sin(lon_rad)

Z = (N * (1 - e2) + h) * np.sin(lat_rad)

# ============================================================
# 7. CARTESIANAS -> ESFÉRICAS
# ============================================================

# ------------------------------------------------------------
# Radio geocéntrico r [m]
# ------------------------------------------------------------

r = np.sqrt(
    X**2 + Y**2 + Z**2
)

# ------------------------------------------------------------
# Colatitud geocéntrica theta [grados]
#
# theta = 0°   -> Polo Norte
# theta = 90°  -> Ecuador
# theta = 180° -> Polo Sur
# ------------------------------------------------------------

theta = np.degrees(
    np.arccos(Z / r)
)

# ------------------------------------------------------------
# Longitud phi [grados]
# ------------------------------------------------------------

phi = np.degrees(
    np.arctan2(Y, X)
)

# ============================================================
# 8. INSERTAR COORDENADAS ESFÉRICAS
# ============================================================

df.insert(0, "r", r)
df.insert(1, "theta", theta)
df.insert(2, "phi", phi)

# ============================================================
# 9. ELIMINAR LATITUD Y LONGITUD ORIGINALES
# ============================================================

df.drop(
    columns=["Lat_Magna", "Long_Magna"],
    inplace=True
)

# ============================================================
# 10. GUARDAR RESULTADO
# ============================================================

df.to_csv(
    archivo_salida,
    sep="\t",
    index=False,
    float_format="%.10f"
)

# ============================================================
# 11. INFORMACIÓN DEL PROCESO
# ============================================================

print("Conversión terminada.")
print("--------------------------------------------")
print(f"Archivo generado:")
print(archivo_salida)
print("--------------------------------------------")
print(f"Número de observaciones: {len(df)}")

print("\nColumnas del archivo de salida:")
print(df.columns.tolist())

print("\nPrimeras observaciones:")
print(df.head())