# Sales Data Analysis Project

This project involves cleaning, loading, and analyzing sales data using Python, PostgreSQL, and visualization tools. The goal is to provide insights into sales performance through ETL processes, EDA, and dashboards.

## Database Structure

The database follows a **star schema** design for efficient querying and analysis:

- **Fact Table: `fact_sales`**
  - Columns: `product_id`, `client_id`, `region_id`, `date_id`, `cantidad`, `precio_unitario`, `descuento`, `costo_envio`, `total_ventas`
  - Contains transactional data with foreign keys to dimensions.

- **Dimension Tables:**
  - `dim_product`: `product_id`, `producto`, `tipo_producto`
  - `dim_client`: `client_id`, `tipo_cliente`, `segmento_cliente`
  - `dim_region`: `region_id`, `ciudad`, `pais`
  - `dim_date`: `date_id`, `fecha`, `year`, `month`

This structure allows for easy aggregation and reporting on sales by product, client, region, and time.

## SQL Queries Developed

Here are some example SQL queries used to extract insights from the star schema:

1. **Total Sales by Product Category**
   ```sql
   SELECT dp.tipo_producto, SUM(fs.total_ventas) AS total_sales
   FROM fact_sales fs
   JOIN dim_product dp ON fs.product_id = dp.product_id
   GROUP BY dp.tipo_producto
   ORDER BY total_sales DESC;
   ```
   *Explanation*: This query aggregates total sales by product type, helping identify top-performing categories.

2. **Monthly Sales Trend**
   ```sql
   SELECT dd.year, dd.month, SUM(fs.total_ventas) AS monthly_sales
   FROM fact_sales fs
   JOIN dim_date dd ON fs.date_id = dd.date_id
   GROUP BY dd.year, dd.month
   ORDER BY dd.year, dd.month;
   ```
   *Explanation*: Tracks sales over time to identify trends and seasonality.

3. **Top 5 Products by Sales**
   ```sql
   SELECT dp.producto, SUM(fs.total_ventas) AS total_sales
   FROM fact_sales fs
   JOIN dim_product dp ON fs.product_id = dp.product_id
   GROUP BY dp.producto
   ORDER BY total_sales DESC
   LIMIT 5;
   ```
   *Explanation*: Identifies the best-selling products for inventory and marketing focus.

4. **Sales by Region**
   ```sql
   SELECT dr.pais, SUM(fs.total_ventas) AS total_sales
   FROM fact_sales fs
   JOIN dim_region dr ON fs.region_id = dr.region_id
   GROUP BY dr.pais
   ORDER BY total_sales DESC;
   ```
   *Explanation*: Analyzes sales performance across countries to target high-potential markets.

## ETL Pipeline in Python

The ETL (Extract, Transform, Load) pipeline consists of three Python scripts:

1. **`01_data_cleaning.py`**: 
   - Extracts data from `Data/Datos.csv`.
   - Cleans and normalizes text fields, handles missing values, converts data types, and recalculates sales totals.
   - Outputs cleaned data to `Data/Datos_limpio.csv`.

2. **`02_star_schema_load.py`**:
   - Loads cleaned data into PostgreSQL.
   - Creates dimension tables by deduplicating attributes.
   - Builds the fact table by joining dimensions.
   - Uses SQLAlchemy for efficient bulk inserts.

3. **`03_eda_analysis.py`**:
   - Performs Exploratory Data Analysis (EDA) on cleaned data.
   - Generates visualizations using Seaborn and Matplotlib, saved to `eda/outputs/`.
   - Includes histograms, boxplots, bar charts, line plots, and heatmaps.

## EDA and Key Findings

The EDA revealed several key insights:

- **Sales Distribution**: Sales amounts vary widely, with a right-skewed distribution indicating many small transactions and fewer large ones.
- **Regional Performance**: Colombia, Mexico, and Brazil show strong sales, with certain product categories dominating in each region.
- **Top Products**: The top-selling products are Té, Yogurt, Galletas, Mantequilla, and Queso, accounting for a significant portion of total revenue.
- **Client Segments**: Corporate and Wholesale clients contribute the most to sales.
- **Trends**: Monthly sales show seasonal patterns, with peaks in certain months.
- **Category-Region Heatmap**: Highlights which product types perform best in specific countries, useful for targeted marketing.

## Dashboard Screenshots

Screenshots of the dashboards are available in the `eda/outputs/` folder:

- `01_sales_distribution_hist.png`: Histogram of sales distribution.
- `02_sales_distribution_box.png`: Boxplot of sales.
- `03_sales_by_region_category.png`: Bar chart of sales by region and category.
- `04_top_10_products.png`: Top 10 products by sales.
- `05_sales_by_client_type.png`: Sales by client type.
- `06_monthly_sales_trend.png`: Monthly sales trend line chart.
- `07_heatmap_region_category.png`: Heatmap of region vs. product category.

These visualizations provide a comprehensive view of the data for stakeholders.

## Final Conclusions

The analysis demonstrates a robust ETL pipeline that transforms raw sales data into actionable insights. Key recommendations include focusing marketing efforts on top products and high-performing regions, optimizing inventory for seasonal trends, and targeting corporate clients for higher margins. The star schema enables efficient querying for future analyses. Overall, the project showcases end-to-end data engineering and analytics capabilities.