import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ==================================================
# CONFIGURACIÓN
# ==================================================

st.set_page_config(
    page_title="Dashboard de Ventas",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Dashboard de Ventas")

# ==================================================
# GENERAR DATOS SIMULADOS
# ==================================================

np.random.seed(42)

n = 1000

productos = [
    "Laptop",
    "Mouse",
    "Teclado",
    "Monitor",
    "Impresora"
]

regiones = [
    "Norte",
    "Sur",
    "Este",
    "Oeste"
]

df = pd.DataFrame({
    "Fecha": pd.date_range(
        "2025-01-01",
        periods=n
    ),
    "Producto": np.random.choice(
        productos,
        n
    ),
    "Region": np.random.choice(
        regiones,
        n
    ),
    "Ventas": np.random.randint(
        100,
        5000,
        n
    )
})

# ==================================================
# FILTROS
# ==================================================

st.sidebar.header("Filtros")

region = st.sidebar.multiselect(
    "Seleccione Región",
    opciones := df["Region"].unique(),
    default=opciones
)

df_filtrado = df[
    df["Region"].isin(region)
]

# ==================================================
# KPIs
# ==================================================

ventas_totales = df_filtrado["Ventas"].sum()

venta_promedio = df_filtrado["Ventas"].mean()

num_registros = len(df_filtrado)

c1, c2, c3 = st.columns(3)

c1.metric(
    "Ventas Totales",
    f"${ventas_totales:,.0f}"
)

c2.metric(
    "Venta Promedio",
    f"${venta_promedio:,.0f}"
)

c3.metric(
    "Registros",
    num_registros
)

# ==================================================
# GRÁFICO 1
# VENTAS POR PRODUCTO
# ==================================================

ventas_producto = (
    df_filtrado
    .groupby("Producto")["Ventas"]
    .sum()
    .reset_index()
)

fig1 = px.bar(
    ventas_producto,
    x="Producto",
    y="Ventas",
    color="Ventas",
    title="Ventas por Producto"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# ==================================================
# GRÁFICO 2
# VENTAS POR REGIÓN
# ==================================================

ventas_region = (
    df_filtrado
    .groupby("Region")["Ventas"]
    .sum()
    .reset_index()
)

fig2 = px.pie(
    ventas_region,
    names="Region",
    values="Ventas",
    title="Participación por Región"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# ==================================================
# GRÁFICO 3
# TENDENCIA TEMPORAL
# ==================================================

ventas_fecha = (
    df_filtrado
    .groupby("Fecha")["Ventas"]
    .sum()
    .reset_index()
)

fig3 = px.line(
    ventas_fecha,
    x="Fecha",
    y="Ventas",
    title="Tendencia de Ventas"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# ==================================================
# TABLA
# ==================================================

st.subheader("Datos")

st.dataframe(
    df_filtrado,
    use_container_width=True
)