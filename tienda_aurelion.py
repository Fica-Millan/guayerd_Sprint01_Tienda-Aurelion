# --- INICIO: Configuración de la app y librerías ---
import streamlit as st
import pandas as pd
import os
from PIL import Image  # Para abrir el logo
 
# --- CONFIGURACIÓN INICIAL ---
st.set_page_config(
    page_title="Tienda Aurelion",
    page_icon="🛒",
    layout="wide"
)

# --- TÍTULO PRINCIPAL ---
# Obtener la carpeta donde está este script
ruta_actual = os.path.dirname(__file__)

# Construir la ruta completa al logo
ruta_logo = os.path.join(ruta_actual, "assets", "logo_aurelion.png")

col1, col2 = st.columns([1, 4])  # Definición de columnas 
with col1:
    st.image(ruta_logo, width=180) # Logo de la tienda
with col2:
    st.title("Proyecto Tienda Aurelion")
    st.markdown("Exploración interactiva de datos de ventas y documentación del proyecto.")

# --- CARGA DE DATASETS ---
# Carpeta donde está el script
ruta_actual = os.path.dirname(__file__)

# Diccionario con rutas absolutas
dataset_paths = {
    "Clientes": os.path.join(ruta_actual, "data", "clientes.xlsx"),
    "Productos": os.path.join(ruta_actual, "data", "productos.xlsx"),
    "Ventas": os.path.join(ruta_actual, "data", "ventas.xlsx"),
    "Detalle Ventas": os.path.join(ruta_actual, "data", "detalle_ventas.xlsx")
}

@st.cache_data
def load_dataset(ruta, hoja=0):
    # --- Validar existencia del archivo ---
    if not os.path.exists(ruta):
        st.warning(f"⚠️ El archivo no se encontró: `{ruta}`. Verifica la carpeta `/data`.")
        return None

    # --- Intentar cargar el Excel ---
    try:
        df = pd.read_excel(ruta, sheet_name=hoja)
        return df
    except Exception as e:
        st.warning(f"⚠️ Error al cargar `{ruta}`: {e}")
        return None

# --- Validación inicial de archivos ---
faltantes = [nombre for nombre, ruta in dataset_paths.items() if not os.path.exists(ruta)]
if faltantes:
    for nombre in faltantes:
        st.sidebar.warning(f"⚠️ Falta el archivo de {nombre}: `{dataset_paths[nombre]}`")
else:
    st.sidebar.success("✅ Todos los archivos de datos están disponibles.")


# --- MENÚ LATERAL ---
opcion = st.sidebar.selectbox(
    "📋 Menú principal",
    [
        "Información general",
        "Estadísticas",
        "Ver documentación"
    ]
)

# ======================================================================
# 🟢 OPCIÓN: Información general
# ======================================================================
if opcion == "Información general":
    st.subheader("📄 Información general de los datasets")
    dataset = st.selectbox(
            "Seleccione el dataset que desea visualizar:",
            list(dataset_paths.keys()),
            key="info_dataset"
        )
    ruta = dataset_paths[dataset]
    df = load_dataset(ruta)

    # --- 🔍 Mostrar metadatos del archivo seleccionado ---
    if os.path.exists(ruta):
        info = os.stat(ruta)
        fecha_mod = pd.to_datetime(info.st_mtime, unit='s').strftime('%d/%m/%Y %H:%M')
        tamano_kb = round(info.st_size / 1024, 2)
        st.caption(f"📅 **Última modificación:** {fecha_mod}")
        st.caption(f"💾 **Tamaño del archivo:** {tamano_kb} KB")

    # --- Mostrar datos ---
    if df is not None:
        st.write("**Vista previa de los datos:**")
        st.dataframe(df.reset_index(drop=True).head(), use_container_width=True)
        # Muestra las primeras filas del DataFrame

        st.write("**Estructura de columnas y tipos:**")
        tipos_df = pd.DataFrame({
            "Columna": df.columns,
            "Tipo de dato": df.dtypes.astype(str)
        })

        st.table(tipos_df.reset_index(drop=True))
        st.write("**Cantidad de registros:**", df.shape[0])
    else:
        st.warning("No se pudo cargar el dataset seleccionado.")

# ======================================================================
#  🟢 OPCIÓN: Estadísticas
# ======================================================================
elif opcion == "Estadísticas":
    st.subheader("📊 Estadísticas descriptivas")
    dataset = st.selectbox(
            "Selecciona el dataset:",
            list(dataset_paths.keys()),
            key="stats_dataset"
    )
    ruta = dataset_paths[dataset]
    df = load_dataset(ruta)

    if df is not None:
        st.dataframe(df.describe(include="all"), height=450, use_container_width=True)
    else:
        st.warning("No se pudo cargar el dataset seleccionado.")

# ======================================================================
#  🟢 OPCIÓN: Ver documentación
# ======================================================================
elif opcion == "Ver documentación":
    st.subheader("📘 Documentación del proyecto")
    ruta_md = os.path.join(ruta_actual, "docs", "documentacion_tienda_aurelion.md")

    # Visualización de la documentación técnica en expanders
    
    if os.path.exists(ruta_md):
        with open(ruta_md, "r", encoding="utf-8") as f:
            contenido_md = f.read()
        
        # --- Contexto y objetivo ---
        st.markdown("### Contexto y objetivo")
        with st.expander("Ver detalles"):
            inicio = contenido_md.find("### Tema")
            fin = contenido_md.find("### Fuente")
            st.markdown(contenido_md[inicio:fin], unsafe_allow_html=True)

        # --- Dataset de referencia ---
        st.markdown("### Datasets de referencia")
        with st.expander("Ver detalles"):
            inicio = contenido_md.find("### Fuente")
            fin = contenido_md.find("### Información")
            st.markdown(contenido_md[inicio:fin], unsafe_allow_html=True)

        # --- Metodología ---
        st.markdown("### Metodología e implementación")
        with st.expander("Ver detalles"):
            inicio = contenido_md.find("### Información")
            fin = contenido_md.find("### Pseudocódigo")
            st.markdown(contenido_md[inicio:fin], unsafe_allow_html=True)

        # --- Pseudocódigo ---
        st.markdown("### Pseudocódigo")
        with st.expander("Ver detalles"):
            inicio = contenido_md.find("### Pseudocódigo") + len("### Pseudocódigo")
            fin = contenido_md.find("### Diagrama del flujo")
            st.markdown(contenido_md[inicio:fin], unsafe_allow_html=True)

        # --- Diagrama del flujo ---
        st.markdown("### Diagrama del flujo")
        with st.expander("Ver detalles"):
            col1, col2, col3 = st.columns([1, 2, 1])  # columnas para centrar
            with col2:
                ruta_flujo = os.path.join(ruta_actual, "assets", "flujograma_aurelion.jpg")
                st.image(ruta_flujo, width=600)
    else:
        st.warning("El archivo de documentación no se encontró.")

# --- FOOTER ---
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; font-size: 15px; color: gray;'>
        <p><b>Sprint 01 – Fundamentos de Inteligencia Artificial</b><br>
        Programa Guayerd e IBM</p>
        <p>Desarrollado por <b>Yesica Fica Millán</b> – <a href="https://www.linkedin.com/in/yesica-fica-millan" target="_blank">LinkedIn</a></p>
        <p style='font-size:13px;'>© 2025 Proyecto Tienda Aurelion</p>
    </div>
    """,
    unsafe_allow_html=True
)
