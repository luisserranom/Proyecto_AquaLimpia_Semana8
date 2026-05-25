# =========================
# PREGUNTA 1 - AQUA LIMPIA
# Dashboard exploratorio
# =========================

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import os

# Crear carpetas si no existen
os.makedirs("graficos", exist_ok=True)
os.makedirs("salidas", exist_ok=True)

# Cargar dataset
df = pd.read_excel("datos/dataset_set_A_aguas_residuales.xlsx")

# Revisar datos
print(df.head())
print(df.info())

# =========================
# GRÁFICO 1: Caudal vs DBO salida
# =========================

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="caudal_entrada_m3_d",
    y="DBO_salida_mg_L",
    hue="planta"
)

plt.title("Relación entre caudal de entrada y DBO de salida")
plt.xlabel("Caudal de entrada (m3/d)")
plt.ylabel("DBO de salida (mg/L)")
plt.grid(True)

plt.savefig("graficos/pregunta1_scatter_caudal_dbo.png", dpi=300, bbox_inches="tight")
plt.show()

# =========================
# GRÁFICO 2: DBO salida por planta
# =========================

plt.figure(figsize=(10, 6))

sns.boxplot(
    data=df,
    x="planta",
    y="DBO_salida_mg_L"
)

plt.title("Distribución de DBO de salida por planta")
plt.xlabel("Planta de tratamiento")
plt.ylabel("DBO de salida (mg/L)")
plt.grid(True)

plt.savefig("graficos/pregunta1_boxplot_dbo_planta.png", dpi=300, bbox_inches="tight")
plt.show()

# =========================
# DASHBOARD PLOTLY: consumo energético
# =========================

fig = px.bar(
    df,
    x="planta",
    y="energia_aeracion_kWh",
    color="cumplimiento_norma",
    title="Consumo energético por planta según cumplimiento normativo",
    labels={
        "planta": "Planta de tratamiento",
        "energia_aeracion_kWh": "Energía de aireación (kWh)",
        "cumplimiento_norma": "Cumplimiento normativo"
    }
)

fig.write_html("graficos/pregunta1_dashboard_operaciones.html")
fig.show()

# =========================
# REPORTES PARA ÁREAS
# =========================

reporte_operaciones = df[
    [
        "fecha_registro",
        "planta",
        "caudal_entrada_m3_d",
        "DBO_entrada_mg_L",
        "DBO_salida_mg_L",
        "energia_aeracion_kWh",
        "lodos_generados_kg_d"
    ]
]

reporte_ambiental = df[
    [
        "fecha_registro",
        "planta",
        "DBO_salida_mg_L",
        "cumplimiento_norma"
    ]
]

reporte_operaciones.to_excel("salidas/reporte_operaciones.xlsx", index=False)
reporte_ambiental.to_excel("salidas/reporte_gestion_ambiental.xlsx", index=False)

print("Pregunta 1 ejecutada correctamente.")
print("Gráficos guardados en carpeta graficos.")
print("Reportes guardados en carpeta salidas.")


# ==================================================
# PREGUNTA 2
# DASHBOARD EXPLORATORIO - AQUA LIMPIA
# ==================================================

import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

# ==================================================
# GRÁFICO 1
# DBO salida por planta
# ==================================================

plt.figure(figsize=(10,6))

sns.boxplot(
    data=df,
    x="planta",
    y="DBO_salida_mg_L"
)

plt.title("Distribución de DBO de salida por planta")
plt.xlabel("Planta")
plt.ylabel("DBO salida (mg/L)")

plt.savefig(
    "graficos/pregunta2_boxplot_dbo.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================================
# GRÁFICO 2
# Energía promedio por planta
# ==================================================

plt.figure(figsize=(10,6))

sns.barplot(
    data=df,
    x="planta",
    y="energia_aeracion_kWh"
)

plt.title("Consumo energético por planta")
plt.xlabel("Planta")
plt.ylabel("Energía aireación (kWh)")

plt.savefig(
    "graficos/pregunta2_barplot_energia.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================================
# GRÁFICO 3
# Caudal vs DBO salida
# ==================================================

plt.figure(figsize=(10,6))

sns.scatterplot(
    data=df,
    x="caudal_entrada_m3_d",
    y="DBO_salida_mg_L",
    hue="planta"
)

plt.title("Relación entre caudal y DBO de salida")
plt.xlabel("Caudal entrada (m3/d)")
plt.ylabel("DBO salida (mg/L)")

plt.savefig(
    "graficos/pregunta2_scatter_caudal_dbo.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================================
# DASHBOARD INTERACTIVO PLOTLY
# ==================================================

fig = px.scatter(
    df,
    x="caudal_entrada_m3_d",
    y="DBO_salida_mg_L",
    color="planta",
    size="energia_aeracion_kWh",
    hover_data=[
        "fecha_registro",
        "DBO_entrada_mg_L",
        "SST_entrada_mg_L",
        "pH_entrada",
        "cumplimiento_norma"
    ],
    title="Dashboard exploratorio del desempeño operacional"
)

fig.write_html(
    "graficos/pregunta2_dashboard.html"
)

fig.show()

print("Pregunta 2 ejecutada correctamente.")



# ==================================================
# PREGUNTA 3
# COSTOS OPERACIONALES Y PRODUCCIÓN
# ==================================================

# -------------------------
# Gráfico 1
# Energía vs caudal
# -------------------------

plt.figure(figsize=(10,6))

sns.scatterplot(
    data=df,
    x="caudal_entrada_m3_d",
    y="energia_aeracion_kWh",
    hue="planta"
)

plt.title("Relación entre caudal y consumo energético")
plt.xlabel("Caudal de entrada (m3/d)")
plt.ylabel("Energía aireación (kWh)")

plt.savefig(
    "graficos/pregunta3_scatter_energia_caudal.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# -------------------------
# Gráfico 2
# Lodos generados vs energía
# -------------------------

plt.figure(figsize=(10,6))

sns.scatterplot(
    data=df,
    x="lodos_generados_kg_d",
    y="energia_aeracion_kWh",
    hue="planta"
)

plt.title("Relación entre lodos generados y consumo energético")
plt.xlabel("Lodos generados (kg/d)")
plt.ylabel("Energía aireación (kWh)")

plt.savefig(
    "graficos/pregunta3_scatter_lodos_energia.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# -------------------------
# Gráfico 3
# Matriz de correlación
# -------------------------

plt.figure(figsize=(10,8))

correlacion = df[
    [
        "caudal_entrada_m3_d",
        "DBO_entrada_mg_L",
        "energia_aeracion_kWh",
        "lodos_generados_kg_d",
        "DBO_salida_mg_L"
    ]
].corr()

sns.heatmap(
    correlacion,
    annot=True,
    cmap="Blues"
)

plt.title("Matriz de correlación de variables operacionales")

plt.savefig(
    "graficos/pregunta3_heatmap_correlacion.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Pregunta 3 ejecutada correctamente.")


# ==================================================
# PREGUNTA 4
# ÁRBOL DE DECISIÓN
# ==================================================

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.tree import plot_tree
from sklearn.metrics import accuracy_score

# -------------------------
# Variables predictoras
# -------------------------

X = df[
    [
        "caudal_entrada_m3_d",
        "DBO_entrada_mg_L",
        "SST_entrada_mg_L",
        "pH_entrada",
        "energia_aeracion_kWh",
        "lodos_generados_kg_d",
        "DBO_salida_mg_L"
    ]
]

# -------------------------
# Variable objetivo
# -------------------------

y = df["cumplimiento_norma"]

# -------------------------
# División entrenamiento/prueba
# -------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42
)

# -------------------------
# Modelo árbol de decisión
# -------------------------

modelo_arbol = DecisionTreeClassifier(
    max_depth=4,
    random_state=42
)

modelo_arbol.fit(X_train, y_train)

# -------------------------
# Predicciones
# -------------------------

y_pred = modelo_arbol.predict(X_test)

# -------------------------
# Accuracy
# -------------------------

accuracy = accuracy_score(y_test, y_pred)

print("Accuracy Árbol de Decisión:", accuracy)

# -------------------------
# Visualización del árbol
# -------------------------

plt.figure(figsize=(18,10))

plot_tree(
    modelo_arbol,
    feature_names=X.columns,
    class_names=["No Cumple", "Cumple"],
    filled=True
)

plt.title("Árbol de decisión para cumplimiento normativo")

plt.savefig(
    "graficos/pregunta4_arbol_decision.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Pregunta 4 ejecutada correctamente.")

# ==================================================
# PREGUNTA 5
# SOBREAJUSTE Y VALIDACIÓN CRUZADA
# ==================================================

from sklearn.model_selection import cross_val_score

# -------------------------
# Accuracy entrenamiento
# -------------------------

train_score = modelo_arbol.score(X_train, y_train)

# -------------------------
# Accuracy prueba
# -------------------------

test_score = modelo_arbol.score(X_test, y_test)

print("Accuracy entrenamiento:", train_score)
print("Accuracy prueba:", test_score)

# -------------------------
# Validación cruzada
# -------------------------

scores_cv = cross_val_score(
    modelo_arbol,
    X,
    y,
    cv=5
)

print("Scores validación cruzada:", scores_cv)
print("Promedio validación cruzada:", scores_cv.mean())

# -------------------------
# Gráfico comparación
# -------------------------

metricas = ["Entrenamiento", "Prueba", "Validación Cruzada"]
valores = [
    train_score,
    test_score,
    scores_cv.mean()
]

plt.figure(figsize=(8,6))

sns.barplot(
    x=metricas,
    y=valores
)

plt.title("Comparación de desempeño del modelo")
plt.ylabel("Accuracy")

plt.savefig(
    "graficos/pregunta5_sobreajuste.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Pregunta 5 ejecutada correctamente.")

# ==================================================
# PREGUNTA 6
# MÉTRICAS Y COMPARACIÓN DE MODELOS
# ==================================================

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

# -------------------------
# RANDOM FOREST
# -------------------------

modelo_rf = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

modelo_rf.fit(X_train, y_train)

# -------------------------
# Predicciones
# -------------------------

y_pred_arbol = modelo_arbol.predict(X_test)
y_pred_rf = modelo_rf.predict(X_test)

# -------------------------
# MÉTRICAS ÁRBOL
# -------------------------

accuracy_arbol = accuracy_score(y_test, y_pred_arbol)
precision_arbol = precision_score(y_test, y_pred_arbol)
recall_arbol = recall_score(y_test, y_pred_arbol)
f1_arbol = f1_score(y_test, y_pred_arbol)

# -------------------------
# MÉTRICAS RANDOM FOREST
# -------------------------

accuracy_rf = accuracy_score(y_test, y_pred_rf)
precision_rf = precision_score(y_test, y_pred_rf)
recall_rf = recall_score(y_test, y_pred_rf)
f1_rf = f1_score(y_test, y_pred_rf)

# -------------------------
# RESULTADOS TERMINAL
# -------------------------

print("\n===== ÁRBOL DE DECISIÓN =====")
print("Accuracy:", accuracy_arbol)
print("Precision:", precision_arbol)
print("Recall:", recall_arbol)
print("F1-score:", f1_arbol)

print("\n===== RANDOM FOREST =====")
print("Accuracy:", accuracy_rf)
print("Precision:", precision_rf)
print("Recall:", recall_rf)
print("F1-score:", f1_rf)

# -------------------------
# REPORTE CLASIFICACIÓN
# -------------------------

print("\n===== REPORTE RANDOM FOREST =====")
print(classification_report(y_test, y_pred_rf))

# -------------------------
# GRÁFICO COMPARATIVO
# -------------------------

modelos = ["Árbol", "Random Forest"]
accuracies = [accuracy_arbol, accuracy_rf]

plt.figure(figsize=(8,6))

sns.barplot(
    x=modelos,
    y=accuracies
)

plt.title("Comparación de accuracy entre modelos")
plt.ylabel("Accuracy")

plt.savefig(
    "graficos/pregunta6_comparacion_modelos.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Pregunta 6 ejecutada correctamente.")