
# ============================================================
# PROYECTO: ENTENDIENDO STREAMLIT
# APLICACIÓN: DASHBOARD DE ANÁLISIS EXPLORATORIO
# ============================================================

# 1. IMPORTAR LIBRERÍAS
import streamlit as st
import pandas as pd

# ============================================================
# 2. CONFIGURACIÓN DE LA APLICACIÓN
# ============================================================

st.set_page_config(
    page_title="Dashboard Analítico",
    page_icon="📊",
    layout="wide"
)

# ============================================================
# 3. ENCABEZADO
# ============================================================

st.title("📊 ENTENDIENDO STREAMLIT")

st.subheader("Aplicación de análisis exploratorio de datos")

st.write("""
Esta aplicación permite cargar archivos CSV y Excel,
explorar información, calcular estadísticas y visualizar
variables mediante gráficos.
""")

st.divider()

# ============================================================
# 4. CARGA DE ARCHIVOS
# ============================================================

st.sidebar.header("📂 Cargar información")

archivo = st.sidebar.file_uploader(
    "Selecciona un archivo",
    type=["csv", "xlsx"]
)

# ============================================================
# 5. PROCESAMIENTO DE LA INFORMACIÓN
# ============================================================

if archivo is not None:

    try:

        # Leer archivo CSV
        if archivo.name.lower().endswith(".csv"):

            df = pd.read_csv(archivo)

        # Leer archivo Excel
        elif archivo.name.lower().endswith(".xlsx"):

            df = pd.read_excel(archivo)

        # Verificar que existan datos
        if df.empty:

            st.warning("El archivo no contiene registros.")

        else:

            # =================================================
            # 6. INDICADORES GENERALES
            # =================================================

            st.header("1. Indicadores generales")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Registros",
                f"{len(df):,}"
            )

            col2.metric(
                "Variables",
                len(df.columns)
            )

            col3.metric(
                "Valores nulos",
                int(df.isnull().sum().sum())
            )

            col4.metric(
                "Duplicados",
                int(df.duplicated().sum())
            )

            # =================================================
            # 7. EXPLORACIÓN DE DATOS
            # =================================================

            st.divider()

            st.header("2. Exploración de datos")

            st.subheader("Vista de la información")

            st.dataframe(
                df,
                use_container_width=True
            )

            # =================================================
            # 8. INFORMACIÓN DE LAS VARIABLES
            # =================================================

            st.subheader("Estructura de los datos")

            informacion = pd.DataFrame({
                "Variable": df.columns,
                "Tipo de dato": df.dtypes.astype(str).values,
                "Valores nulos": df.isnull().sum().values,
                "Valores únicos": df.nunique().values
            })

            st.dataframe(
                informacion,
                use_container_width=True
            )

            # =================================================
            # 9. ESTADÍSTICAS DESCRIPTIVAS
            # =================================================

            st.divider()

            st.header("3. Estadísticas descriptivas")

            st.dataframe(
                df.describe(include="all").transpose(),
                use_container_width=True
            )

            # =================================================
            # 10. VISUALIZACIÓN DE VARIABLES NUMÉRICAS
            # =================================================

            st.divider()

            st.header("4. Análisis de variables numéricas")

            variables_numericas = df.select_dtypes(
                include="number"
            ).columns.tolist()

            if variables_numericas:

                variable = st.selectbox(
                    "Selecciona una variable numérica",
                    variables_numericas
                )

                # Crear histograma sin dependencia externa
                valores = df[variable].dropna()
                histogram = (
                    pd.cut(valores, bins=15)
                    .value_counts()
                    .sort_index()
                )

                st.subheader("Distribución de " + variable)
                st.bar_chart(
                    histogram.rename("Frecuencia")
                )

            else:

                st.info(
                    "El archivo no contiene variables numéricas."
                )

            # =================================================
            # 11. VISUALIZACIÓN DE VARIABLES CATEGÓRICAS
            # =================================================

            st.divider()

            st.header("5. Análisis de variables categóricas")

            variables_categoricas = df.select_dtypes(
                include=["object", "category", "bool"]
            ).columns.tolist()

            if variables_categoricas:

                categoria = st.selectbox(
                    "Selecciona una variable categórica",
                    variables_categoricas
                )

                conteo = (
                    df[categoria]
                    .astype("string")
                    .fillna("Sin información")
                    .value_counts()
                    .head(10)
                )

                st.bar_chart(conteo)

            else:

                st.info(
                    "El archivo no contiene variables categóricas."
                )

            # =================================================
            # 12. MATRIZ DE CORRELACIÓN
            # =================================================

            st.divider()

            st.header("6. Correlación entre variables")

            if len(variables_numericas) >= 2:

                correlacion = df[variables_numericas].corr()

                st.dataframe(
                    correlacion.style.format("{:.2f}"),
                    use_container_width=True
                )

            else:

                st.info(
                    "Se necesitan al menos dos variables numéricas."
                )

            # =================================================
            # 13. DESCARGAR RESULTADOS
            # =================================================

            st.divider()

            st.header("7. Descargar información")

            csv = df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="📥 Descargar datos CSV",
                data=csv,
                file_name="datos_analizados.csv",
                mime="text/csv"
            )

            st.success(
                "Análisis completado correctamente."
            )

    except Exception as error:

        st.error(
            "No fue posible procesar el archivo."
        )

        st.exception(error)

# ============================================================
# 14. PANTALLA INICIAL
# ============================================================

else:

    st.info(
        "Selecciona un archivo desde el menú lateral "
        "para comenzar el análisis."
    )

    st.subheader("Contenido del dashboard")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        **Exploración de datos**

        - Número de registros.
        - Número de variables.
        - Valores nulos.
        - Registros duplicados.
        """)

    with col2:

        st.markdown("""
        **Visualización**

        - Histogramas.
        - Gráficos de barras.
        - Estadísticas descriptivas.
        - Matriz de correlación.
        """)

    st.caption(
        "Proyecto educativo de análisis de datos con Streamlit y Python."
    )
