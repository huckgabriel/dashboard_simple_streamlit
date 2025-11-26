# Data Visualization Dashboard con Streamlit

Este proyecto es un **dashboard interactivo** desarrollado con [Streamlit](https://streamlit.io/) para explorar y comparar diferentes bibliotecas de visualización en Python:

- **Matplotlib**: biblioteca base para gráficos 2D.
- **Seaborn**: visualizaciones estadísticas de alto nivel.
- **Plotly Express**: gráficos interactivos.
- **Streamlit**: framework para construir aplicaciones web de datos de forma rápida.

La aplicación utiliza dos conjuntos de datos de ejemplo:

- `programming_languages.csv`: información sobre la popularidad de lenguajes de programación.
- `iris_dataset.csv`: clásico dataset de Iris para análisis de variables morfológicas por especie.

---

## Funcionalidades principales

- Sección de **Introducción** con descripción de las bibliotecas utilizadas.
- **Visualizaciones con Matplotlib**:
  - Gráfico de dispersión (scatter) de popularidad de lenguajes.
  - Gráfico de barras de popularidad de lenguajes.
- **Visualizaciones con Seaborn**:
  - Gráfico de violín para la longitud del sépalo por especie.
  - Gráfico de cajas (boxplot) para la longitud del sépalo por especie.
- **Visualizaciones interactivas con Plotly**:
  - Gráfico de líneas sobre la popularidad de lenguajes.
  - Gráfico de torta (pie chart) de distribución de popularidad.
- **Sección interactiva**:
  - Selector de dataset: `Lenguajes de Programación` o `Iris Dataset`.
  - Selector de tipo de gráfico: Barras, Dispersión o Línea.
  - Selectores de columnas para ejes X e Y.
  - Renderizado dinámico del gráfico según las opciones elegidas.
- Manejo básico de errores:
  - Mensajes de error si los archivos de datos no se encuentran en la ruta indicada.

---

## 📁 Estructura del proyecto

Ejemplo de estructura de carpetas recomendada:

```bash
Dashboard-Streamlit/
├── app.py
├── data/
│   ├── programming_languages.csv
│   └── iris_dataset.csv
└── README.md
