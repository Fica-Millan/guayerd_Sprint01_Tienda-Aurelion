# Instrucciones para usar Copilot / Chat GPT

<details>
<summary><span style="font-size:1.5em; font-weight:bold;"> 📚 Índice de contenidos</span></summary>

- [Instrucciones para usar Copilot / Chat GPT](#instrucciones-para-usar-copilot--chat-gpt)
  - [1. Introducción](#1-introducción)
  - [2. Consideraciones](#2-consideraciones)
  - [3. Registro de ajustes y soluciones](#3-registro-de-ajustes-y-soluciones)
    - [3.1. Creación de aplicación](#31-creación-de-aplicación)
    - [3.2. Creación de aplicación con Streamlit](#32-creación-de-aplicación-con-streamlit)
    - [3.3. Duplicación de columnas en la vista previa de datos](#33-duplicación-de-columnas-en-la-vista-previa-de-datos)
    - [3.4. Error con st.write() y parámetro no reconocido](#34-error-con-stwrite-y-parámetro-no-reconocido)
    - [3. 5. Scroll vertical en la visualización de st.dataframe](#3-5-scroll-vertical-en-la-visualización-de-stdataframe)
    - [3. 6. Altura dinámica (“auto”) en tablas](#3-6-altura-dinámica-auto-en-tablas)
    - [3. 7. Tamaño y centrado del diagrama de flujo](#3-7-tamaño-y-centrado-del-diagrama-de-flujo)
    - [Resumen general](#resumen-general)
  - [4. Creación del logo](#4-creación-del-logo)
  - [5. Conclusión](#5-conclusión)

</details>

---
## 1. Introducción

El proyecto Tienda Aurelion forma parte del Sprint 01 dentro del programa de Fundamentos de Inteligencia Artificial dictado por Guayerd e IBM. Se trata de una aplicación interactiva desarrollada con Streamlit para explorar datos de ventas y mostrar documentación embebida. Durante el desarrollo se utilizaron herramientas de asistencia como ChatGPT y Copilot para mejorar la escritura del código.

## 2. Consideraciones 

Dado que no se disponía de créditos para poder utilizar GitHub Copilot en Visual Studio Code, se decidió utilizar ChatGPT.

## 3. Registro de ajustes y soluciones 

### 3.1. Creación de aplicación

**Problema**:
Se le solicitó a ChatGPT ayuda para la creación de una aplicación que cubra los requisitos del Sprint 01.

**Solución**:
El asistente proporcionó una propuesta integral de estructura y desarrollo para el proyecto “Tienda Aurelion”, en cumplimiento de los requerimientos académicos: documentación, desarrollo técnico, programa interactivo y uso de GitHub Copilot.

En este caso se rechaza la propuesta ya que se decide ir paso a paso en cada punto solicitado.

### 3.2. Creación de aplicación con Streamlit

**Problema**:
Se solicita ayuda para armar la aplicación con Streamlit

**Solución**:

🔹 PASO 1 - Instalar Streamlit

Abrí tu terminal (dentro del entorno del proyecto) y ejecutá:

```bash
pip install streamlit pandas
```

🔹 PASO 2 - Crear el archivo principal tienda_aurelion.py

A continuación, te dejo una versión totalmente funcional que integra:

- Exploración de datos (información general, estadísticas y búsqueda).
- Visualización de tu documentación .md directamente dentro de la app.
- Un diseño limpio y adaptable.

```python
import streamlit as st
import pandas as pd
import os

# --- CONFIGURACIÓN INICIAL ---
st.set_page_config(
    page_title="Tienda Aurelion 🛒",
    page_icon="🛍️",
    layout="wide"
)

# --- TÍTULO PRINCIPAL ---
st.title("🛒 Proyecto Tienda Aurelion")
st.markdown("Exploración interactiva de datos de ventas y documentación del proyecto.")

# --- CARGA DEL DATASET ---
@st.cache_data
def cargar_datos(ruta):
    try:
        df = pd.read_csv(ruta)
        return df
    except Exception as e:
        st.error(f"Error al cargar el dataset: {e}")
        return None

ruta_dataset = "ventas_aurelion.csv"
df = cargar_datos(ruta_dataset)

# --- MENÚ LATERAL ---
opcion = st.sidebar.selectbox(
    "📋 Menú principal",
    ["Información general", "Estadísticas", "Buscar producto", "Ver documentación"]
)

# --- OPCIÓN 1: Información general ---
if opcion == "Información general":
    st.subheader("📄 Información general del dataset")
    if df is not None:
        st.write("**Vista previa de los datos:**")
        st.dataframe(df.head())
        st.write("**Estructura:**")
        st.write(df.dtypes)
        st.write("**Cantidad de registros:**", df.shape[0])
    else:
        st.warning("No se pudo cargar el dataset.")

# --- OPCIÓN 2: Estadísticas ---
elif opcion == "Estadísticas":
    st.subheader("📊 Estadísticas descriptivas")
    if df is not None:
        st.write(df.describe())
    else:
        st.warning("No se pudo cargar el dataset.")

# --- OPCIÓN 3: Buscar producto ---
elif opcion == "Buscar producto":
    st.subheader("🔍 Buscar producto")
    if df is not None and "Producto" in df.columns:
        producto = st.text_input("Ingrese el nombre del producto:")
        if producto:
            resultados = df[df["Producto"].str.contains(producto, case=False, na=False)]
            if len(resultados) > 0:
                st.success(f"Se encontraron {len(resultados)} resultados:")
                st.dataframe(resultados)
            else:
                st.warning("No se encontraron coincidencias.")
    else:
        st.info("El dataset no contiene una columna llamada 'Producto'.")

# --- OPCIÓN 4: Ver documentación ---
elif opcion == "Ver documentación":
    st.subheader("📘 Documentación del proyecto")
    ruta_md = "documentacion_tienda_aurelion.md"
    if os.path.exists(ruta_md):
        with open(ruta_md, "r", encoding="utf-8") as f:
            contenido_md = f.read()
        st.markdown(contenido_md, unsafe_allow_html=True)
    else:
        st.warning("El archivo de documentación no se encontró.")
```

🔹PASO 3 - Ejecutar la app

Desde la terminal (en la carpeta del proyecto):

```bash
streamlit run tienda_aurelion.py
```

Esto abrirá automáticamente una pestaña en tu navegador con la app funcionando (por defecto en http://localhost:8501).

🔹 PASO 4 - Mostrar tu documentación dentro de Streamlit

El bloque que lee el .md ya lo hace con:

```python
st.markdown(contenido_md, unsafe_allow_html=True)
```

Así tu archivo documentacion_tienda_aurelion.md se mostrará dentro de la app (con títulos, tablas y secciones).

### 3.3. Duplicación de columnas en la vista previa de datos

**Problema**:
En la vista previa del dataset se muestran dos veces las columnas de ID: una con el índice numérico automático de pandas y otra con el campo de ID real.

**Solución**:
Se ajustó la carga del DataFrame utilizando index_col=0 al leer el archivo, o alternativamente, se reinició el índice antes de mostrar los datos:

```python
st.dataframe(df.reset_index(drop=True))
```

Esto eliminó la columna duplicada en la visualización de Streamlit.

### 3.4. Error con st.write() y parámetro no reconocido

**Problema**:
Se utilizó st.write(df.describe(include="all"), use_container_width=True), lo que generó el error:

```python
TypeError: WriteMixin.write() got an unexpected keyword argument 'use_container_width'
```

**Causa**:
El parámetro use_container_width no es válido para st.write().

**Solución**:
Se reemplazó por st.dataframe(), que sí admite dicho parámetro:

```python
st.dataframe(df.describe(include="all"), use_container_width=True)
```

### 3. 5. Scroll vertical en la visualización de st.dataframe

**Problema**:
A pesar del ajuste anterior, la tabla seguía mostrando scroll vertical, dificultando la lectura de la descripción del dataset.

**Solución**:
Se agregó el parámetro height para definir el alto visible del contenedor:

```python
st.dataframe(df.describe(include="all"), height=450, use_container_width=True)
```

### 3. 6. Altura dinámica (“auto”) en tablas

**Consulta**:
Se preguntó si era posible definir un alto “automático” en lugar de un valor fijo (height=450).

**Respuesta**:
Actualmente, Streamlit no admite un valor dinámico o “auto” para la altura del dataframe. El parámetro requiere un valor numérico explícito en píxeles. La recomendación es ajustar manualmente según el contenido promedio.

### 3. 7. Tamaño y centrado del diagrama de flujo

**Problema**:
La imagen del flujograma (flujograma_aurelion.png) se mostraba demasiado grande y alineada a la izquierda.

**Soluciones**:

- Reducción del tamaño, se reemplazó use_container_width=True por un ancho fijo:

```python
st.image("./assets/flujograma_aurelion.png", width=600)
```

- Centrado de la imagen, Streamlit no ofrece alineación directa, por lo que se implementó un centrado visual usando columnas:

```python
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.image("./assets/flujograma_aurelion.png", width=600)
```

De esta forma, la imagen queda centrada dentro del expander mediante márgenes laterales proporcionados por las columnas vacías.

### Resumen general

Durante el proceso se abordaron y resolvieron los siguientes temas técnicos:

| Tema                                | Tipo de ajuste              | Solución aplicada                                                                                                   | Impacto                                                                                    |
| ----------------------------------- | --------------------------- | ------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| Creación de aplicación inicial      | Enfoque metodológico        | Se rechazó la propuesta integral inicial y se decidió avanzar paso a paso por cada punto solicitado.                | Permitió un desarrollo más controlado y alineado a los requerimientos académicos.          |
| Creación de app con Streamlit       | Implementación técnica      | Desarrollo de un script completo (`tienda_aurelion.py`) con carga de dataset, exploración y vista de documentación. | Proporcionó una base funcional para la aplicación interactiva y validación de componentes. |
| Duplicación de columnas en la vista | Visualización de datos      | Aplicación de `df.reset_index(drop=True)` para eliminar columna de índice duplicada.                                | Mejoró la presentación y claridad de la vista previa del dataset.                          |
| Error `use_container_width`         | Compatibilidad de funciones | Reemplazo de `st.write()` por `st.dataframe()` para habilitar el parámetro `use_container_width`.                   | Corrigió el error de ejecución y habilitó el ajuste de ancho de tabla.                     |
| Scroll vertical excesivo            | Interfaz de Streamlit       | Inclusión de `height=450` en `st.dataframe()` para controlar el tamaño visible del contenedor.                      | Mejoró la usabilidad y legibilidad de las tablas.                                          |
| Alto dinámico inexistente           | Limitación de Streamlit     | Confirmación de que no existe altura automática (“auto”); se debe definir un valor fijo en píxeles.                 | Evitó intentos de configuración inválidos y aclaró límites de la herramienta.              |
| Imagen sobredimensionada            | Estética visual             | Ajuste del ancho mediante `width=600` en `st.image()`.                                                              | Logró una visualización proporcionada de los recursos gráficos.                            |
| Alineación del flujograma           | Diseño visual               | Centrado mediante estructura de columnas (`st.columns([1,2,1])`).                                                   | Mejoró la presentación visual y el equilibrio estético en la interfaz.                     |

## 4. Creación del logo

Para crear el logo que se utilizará en Tienda Aurelion, se utilizó Copilot desktop y se generó mediante el siguiente prompt:

```text
quiero que hagas el logo para un supermercado minorista llamado Aurelion, quiero que tenga colores vibrantes, que sea de tamaño rectangular, donde se vean diferentes productos comestibles y en el medio que se destaque el nombre del comercio.
```

## 5. Conclusión

El desarrollo de la aplicación _Tienda Aurelion_ permitió explorar la integración entre Python, Streamlit y herramientas de asistencia como ChatGPT y Copilot.  
El registro de incidencias y soluciones documentado en este archivo refleja la evolución técnica del proyecto y facilita su futura reproducción y mantenimiento.
