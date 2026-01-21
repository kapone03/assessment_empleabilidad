import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import time

# 1. Configuracion inicial
print("="*40)
print("   INICIANDO CARGA A POSTGRESQL")
print("="*40)

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    print("ERROR: No se encontro DATABASE_URL")
    exit()

# 2. Conectar a la base de datos
try:
    engine = create_engine(DATABASE_URL)
    print("Conexion establecida exitosamente con PostgreSQL")
except Exception as e:
    print(f"ERROR DE CONEXION: {e}")
    exit()

# 3. Leer el CSV limpio
csv_path = "Data/Datos_limpio.csv"
if not os.path.exists(csv_path):
    print(f"ERROR: No existe '{csv_path}'.")
    exit()

# Cargamos asegurando que la fecha se lea correctamente
df = pd.read_csv(csv_path)
df["fecha"] = pd.to_datetime(df["fecha"])

# Generar year y month si no existen
if 'year' not in df.columns or 'month' not in df.columns:
    print("Generando columnas de tiempo faltantes...")
    df['year'] = df['fecha'].dt.year
    df['month'] = df['fecha'].dt.month

print(f"Datos listos: {len(df)} filas detectadas.")

# 4. Generar Dimensiones
print("\n--- Generando Modelo Estrella ---")

dim_product = df[["producto", "tipo_producto"]].drop_duplicates().reset_index(drop=True)
dim_product["product_id"] = dim_product.index + 1
print(f"Dimension Producto: {len(dim_product)} productos unicos.")

dim_client = df[["tipo_cliente", "segmento_cliente"]].drop_duplicates().reset_index(drop=True)
dim_client["client_id"] = dim_client.index + 1
print(f"Dimension Cliente: {len(dim_client)} categorias.")

dim_region = df[["ciudad", "pais"]].drop_duplicates().reset_index(drop=True)
dim_region["region_id"] = dim_region.index + 1
print(f"Dimension Region: {len(dim_region)} regiones.")

dim_date = df[["fecha", "year", "month"]].drop_duplicates().reset_index(drop=True)
dim_date["date_id"] = dim_date.index + 1
print(f"Dimension Fecha: {len(dim_date)} fechas unicas.")

# 5. Crear Tabla de Hechos
print("\nCruzando tablas para generar Fact Table...")
fact_sales = (
    df.merge(dim_product, on=["producto", "tipo_producto"])
    .merge(dim_client, on=["tipo_cliente", "segmento_cliente"])
    .merge(dim_region, on=["ciudad", "pais"])
    .merge(dim_date, on=["fecha", "year", "month"])
)

fact_sales = fact_sales[[
    "product_id", "client_id", "region_id", "date_id",
    "cantidad", "precio_unitario", "descuento", "costo_envio", "total_ventas"
]]
print(f"Fact Table lista con {len(fact_sales)} registros.")

# 6. Carga final
tablas = {
    "dim_product": dim_product,
    "dim_client": dim_client,
    "dim_region": dim_region,
    "dim_date": dim_date,
    "fact_sales": fact_sales
}

print("\n--- Subiendo tablas a la Base de Datos ---")
for nombre, data in tablas.items():
    inicio = time.time()
    print(f"Cargando {nombre} ({len(data)} filas)...", end=" ", flush=True)
    
    # Subir a Postgres
    data.to_sql(nombre, engine, if_exists="replace", index=False, method="multi", chunksize=5000)
    
    fin = time.time()
    print(f"Listo ({round(fin - inicio, 2)}s)")

print("\n" + "="*40)
print("   PROCESO COMPLETADO EXITOSAMENTE")
print("="*40)