# IMPORTACIÓN DE LIBRERÍAS
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

# CARGA DEL DATASET
df = pd.read_excel("datos/dataset_set_A_aguas_residuales.xlsx")

print(df.head())

# INFORMACIÓN GENERAL

print(df.info())

# DASHBOARD EXPLORATORIO

# 1. Relación entre caudal y DBO salida
plt.figure(figsize=(10,6))

sns.scatterplot(
    data=df,
    x="caudal_entrada_m3_d",
    y="DBO_salida_mg_L",
    hue="planta"
)

plt.title("Relación entre caudal de entrada y DBO de salida")
plt.xlabel("Caudal de entrada (m3/d)")
plt.ylabel("DBO salida (mg/L)")

plt.savefig("graficos/scatter_caudal_dbo.png", dpi=300, bbox_inches="tight")

plt.show()

# BOXPLOT POR PLANTA

plt.figure(figsize=(10,6))

sns.boxplot(
    data=df,
    x="planta",
    y="DBO_salida_mg_L"
)

plt.title("Distribución DBO de salida por planta")

plt.savefig("graficos/boxplot_dbo.png")

plt.show()

# DASHBOARD PLOTLY

fig = px.bar(
    df,
    x="planta",
    y="consumo_energia_kwh",
    color="cumplimiento_normativo",
    title="Consumo energético por planta"
)

fig.write_html("graficos/dashboard_operaciones.html")

fig.show()