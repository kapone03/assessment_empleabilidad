import pandas as pd
import numpy as np
import os

# Configuración de visualización para ver más datos en consola
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

print("--- INICIANDO AUDITORIA DE DATOS ---")

# 1. Cargar datos (ADAPTACIÓN MÍNIMA)

# Crear carpeta Data si no existe
if not os.path.exists("Data"):
    os.mkdir("Data")

# Si el CSV está en la raíz, moverlo a Data usando os
if not os.path.exists("Data/Datos.csv") and os.path.exists("Datos.csv"):
    os.rename("Datos.csv", "Data/Datos.csv")

# Validación original
if not os.path.exists("Data/Datos.csv"):
    print("Error: No se encontro el archivo original en Data/Datos.csv")
    exit()

df = pd.read_csv("Data/Datos.csv")
print(f"Filas totales recibidas: {len(df)}")

# 2. Normalizar columnas
df.columns = df.columns.str.lower().str.strip().str.replace(" ", "_")

# 3. Detectar basura antes de limpiar
sucios = df[
    df['tipo_cliente'].str.contains(' ', na=False) |
    df['tipo_cliente'].str.contains('[a-z]', na=False)
].shape[0]
print(f"Registros con texto mal formateado detectados: {sucios}")

# 4. LIMPIEZA PROFUNDA
def limpiar_celda(txt):
    if pd.isna(txt): 
        return None
    return str(txt).strip().capitalize()

cols_texto = ["producto", "tipo_producto", "ciudad", "pais", "tipo_venta", "tipo_cliente"]
for col in cols_texto:
    df[col] = df[col].apply(limpiar_celda)

# Arreglo especial para Ciudad de México
df["ciudad"] = df["ciudad"].replace({"Ciudad de méxico": "Ciudad de México"})

# 5. ARREGLAR PAÍSES NULOS
print("Buscando ciudades sin pais...")
mapeo_ciudades = {
    "Pereira": "Colombia", "Bogota": "Colombia", "Barranquilla": "Colombia",
    "Bucaramanga": "Colombia", "Medellin": "Colombia", "Cali": "Colombia",
    "Cartagena": "Colombia", "Monterrey": "México", "Puebla": "México", 
    "Tijuana": "México", "Guadalajara": "México", "Cancun": "México", 
    "Leon": "México", "Ciudad de México": "México", "Sao paulo": "Brasil", 
    "Curitiba": "Brasil", "Salvador": "Brasil", "Belo horizonte": "Brasil", 
    "Rio de janeiro": "Brasil", "Fortaleza": "Brasil", "Brasilia": "Brasil"
}

nulos_antes = df["pais"].isna().sum()
df["pais"] = df.apply(lambda r: mapeo_ciudades.get(r["ciudad"], r["pais"]), axis=1)
nulos_despues = df["pais"].isna().sum()
print(f"Paises recuperados: {nulos_antes - nulos_despues}")

# 6. ARREGLAR SEGMENTOS
df["segmento_cliente"] = df["tipo_cliente"].map({
    "Gobierno": "Public",
    "Corporativo": "Business",
    "Mayorista": "Wholesale",
    "Minorista": "Retail"
})

# 7. CONVERTIR NÚMEROS Y FECHAS
df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
numeric_cols = ["cantidad", "precio_unitario", "descuento", "costo_envio"]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df.fillna({"descuento": 0, "costo_envio": 0}, inplace=True)

# 8. RECALCULO DE VENTAS
df["total_ventas"] = (
    df["cantidad"] * df["precio_unitario"] * (1 - df["descuento"]) + df["costo_envio"]
).round(2)

# 9. ELIMINAR LO QUE SIGA MAL
df.dropna(
    subset=["fecha", "producto", "ciudad", "pais", "cantidad", "precio_unitario"],
    inplace=True
)

print("\n--- MUESTRA DE DATOS LIMPIOS ---")
print(df[["fecha", "producto", "ciudad", "pais", "tipo_cliente", "total_ventas"]].head(10))

# Exportar
df.to_csv("Data/Datos_limpio.csv", index=False)
print(f"\nProceso terminado. Filas finales limpias: {len(df)}")
print("Archivo guardado en: Data/Datos_limpio.csv")
