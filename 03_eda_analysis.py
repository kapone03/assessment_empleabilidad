import pandas as pd
import seaborn as sns
import matplotlib
import matplotlib.pyplot as plt
import os

# =============================
# FIX BACKEND (NO TKINTER)
# =============================
matplotlib.use("Agg")

# =============================
# Configuración visual
# =============================
sns.set(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

# =============================
# Crear carpeta de outputs
# =============================
os.makedirs("eda/outputs", exist_ok=True)

# =============================
# Cargar datos
# =============================
df = pd.read_csv("Data/Datos_limpio.csv")

# =============================
# 1. Distribución de ventas
# =============================

plt.figure()
sns.histplot(df["total_ventas"], bins=30, kde=True)
plt.title("Sales Distribution (Histogram)")
plt.xlabel("Total Sales")
plt.ylabel("Frequency")
plt.savefig("eda/outputs/01_sales_distribution_hist.png")
plt.close()

plt.figure()
sns.boxplot(x=df["total_ventas"])
plt.title("Sales Distribution (Boxplot)")
plt.xlabel("Total Sales")
plt.savefig("eda/outputs/02_sales_distribution_box.png")
plt.close()

# =============================
# 2. Ventas por región y categoría
# =============================
region_category = (
    df.groupby(["pais", "tipo_producto"])["total_ventas"]
    .sum()
    .reset_index()
)

plt.figure()
sns.barplot(
    data=region_category,
    x="pais",
    y="total_ventas",
    hue="tipo_producto"
)
plt.title("Total Sales by Region and Category")
plt.xlabel("Country")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.savefig("eda/outputs/03_sales_by_region_category.png")
plt.close()

# =============================
# 3. Top 10 productos
# =============================
top_products = (
    df.groupby("producto")["total_ventas"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

plt.figure()
sns.barplot(
    data=top_products,
    x="total_ventas",
    y="producto"
)
plt.title("Top 10 Products by Total Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product")
plt.savefig("eda/outputs/04_top_10_products.png")
plt.close()

# =============================
# 4. Top clientes
# =============================
top_clients = (
    df.groupby("tipo_cliente")["total_ventas"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

plt.figure()
sns.barplot(
    data=top_clients,
    x="total_ventas",
    y="tipo_cliente"
)
plt.title("Total Sales by Client Type")
plt.xlabel("Total Sales")
plt.ylabel("Client Type")
plt.savefig("eda/outputs/05_sales_by_client_type.png")
plt.close()

# =============================
# 5. Tendencia mensual
# =============================
monthly_sales = (
    df.groupby(["year", "month"])["total_ventas"]
    .sum()
    .reset_index()
)

monthly_sales["year_month"] = (
    monthly_sales["year"].astype(str) + "-" +
    monthly_sales["month"].astype(str)
)

plt.figure()
sns.lineplot(
    data=monthly_sales,
    x="year_month",
    y="total_ventas",
    marker="o"
)
plt.title("Monthly Sales Trend")
plt.xlabel("Year-Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.savefig("eda/outputs/06_monthly_sales_trend.png")
plt.close()

# =============================
# 6. Heatmap región vs categoría
# =============================
heatmap_data = pd.pivot_table(
    df,
    values="total_ventas",
    index="pais",
    columns="tipo_producto",
    aggfunc="sum"
)

plt.figure(figsize=(12, 6))
sns.heatmap(
    heatmap_data,
    annot=True,
    fmt=".0f",
    cmap="Blues"
)
plt.title("Heatmap: Region vs Product Category")
plt.xlabel("Product Category")
plt.ylabel("Country")
plt.savefig("eda/outputs/07_heatmap_region_category.png")
plt.close()

print("✅ EDA completed. Charts saved in eda/outputs/")
