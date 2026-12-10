
# =====================================================
# PROYECTO: DASHBOARD DE VISUALIZACIÓN DE DATOS
# HERRAMIENTA: STREAMLIT
# =====================================================

# 1. Importar las librerías
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 2. Configuración de la página
st.set_page_config(
    page_title="Dashboard Analítico",
    page_icon="📊",
    layout="wide"
)

# 3. Título de la aplicación
st.title("📊 Dashboard de Análisis de Datos")

st.write(
    "Aplicación para cargar, explorar y visualizar "
    "información mediante gráficos."
)

# 4. Cargar archivo
st.sidebar.header("Carga de información")

archivo = st.sidebar.file_uploader(
    "Selecciona un archivo CSV o Excel",
    type=["csv", "xlsx"]
)

# 5. Leer los datos
if archivo is not None:

    if archivo.name.endswith(".csv"):
        df = pd.read_csv(archivo)
    else:
        df = pd.read_excel(archivo)

    # 6. Mostrar información general
    st.header("1. Exploración de datos")

    col1, col2, col3 = st.columns(3)

    col1.metric("Número de registros", len(df))
    col2.metric("Número de columnas", len(df.columns))
    col3.metric("Valores nulos", int(df.isnull().sum().sum()))

    # 7. Mostrar tabla
    st.subheader("Vista de los datos")
    st.dataframe(df, use_container_width=True)

    # 8. Estadísticas descriptivas
    st.subheader("Estadísticas descriptivas")

    st.dataframe(
        df.describe(),
        use_container_width=True
    )

    # 9. Seleccionar variable numérica
    st.header("2. Visualización de datos")

    variables_numericas = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if len(variables_numericas) > 0:

        variable = st.selectbox(
            "Selecciona una variable numérica",
            variables_numericas
        )

        # Crear histograma
        fig, ax = plt.subplots()

        ax.hist(
            df[variable].dropna(),
            bins=15,
            edgecolor="black"
        )

        ax.set_title("Distribución de " + variable)
        ax.set_xlabel(variable)
        ax.set_ylabel("Frecuencia")

        st.pyplot(fig)

        plt.close(fig)

    else:
        st.warning("No existen variables numéricas.")

    # 10. Gráfico de variables categóricas
    variables_categoricas = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    if len(variables_categoricas) > 0:

        st.subheader("Distribución de categorías")

        categoria = st.selectbox(
            "Selecciona una variable categórica",
            variables_categoricas
        )

        conteo = df[categoria].value_counts().head(10)

        st.bar_chart(conteo)

else:

    st.info(
        "Carga un archivo CSV o Excel desde el menú lateral "
        "para comenzar el análisis."
    )

    st.subheader("¿Qué puedes hacer con esta aplicación?")

    st.write("""
    - Consultar registros.
    - Revisar estadísticas descriptivas.
    - Identificar valores nulos.
    - Visualizar distribuciones numéricas.
    - Comparar categorías mediante gráficos.
    """)
