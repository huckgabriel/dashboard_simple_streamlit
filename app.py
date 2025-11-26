import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px


# Configuración de la página
st.set_page_config(
    page_title= "Dashboard",
    page_icon= "📊",
    layout = "wide"
)

# Titulo principal
st.title("📊 Data visualization Dashboard")
st.markdown("Explorando diferentes bibliotecas de visualización en Python")

# 1. Introducción
with st.expander("Introducción", expanded = True):
	st.markdown("""
	Esta aplicación demuestra el uso de diferentes bibliotecas de visualización en python:
	* **Matplotlib**: biblioteca base para la visualización
	* **Seaborn**: visualizaciones estadísticas de alto nivel
	* **Plotly**: gráficos interactivos
	* **Sreamlit**: framework para aplicaciones de datos
	""")
	
try:
        path_prog = 'D:/Desarrollo/Dashboard - Streamlit/data/programming_languages.csv'
        path_iris = 'D:/Desarrollo/Dashboard - Streamlit/data/iris_dataset.csv'
        prog_df = pd.read_csv(path_prog, sep = ',')
        iris_df = pd.read_csv(path_iris, sep = ',')
        st.success("Datos cargados exitosamente")
        
        # 3. Visualizaciones con Matplotlib
        st.header("Visualizaciones con Matplotlib")

        with st.container():
            col1, col2 = st.columns(2)
            with col1:                  
                st.subheader("Gráfico de dispersión")
                fig, ax = plt.subplots(figsize = (8, 6))
                languages = prog_df['title'].head(5)
                popularity = prog_df['languageRank'].head(5)
                ax.scatter(languages, popularity, color = 'blue', alpha = 0.6)
                plt.xticks(rotation = 45)
                plt.title('Popularidad de lenguajes de programación')
                plt.xlabel('Lenguaje')
                plt.ylabel('Popularidad')
                plt.grid()
                st.pyplot(fig)
                plt.close()

            with col2: 
                st.subheader("Gráfico de barras")
                fig, ax = plt.subplots(figsize = (8, 6))
                languages = prog_df['title'].head(5)
                popularity = prog_df['languageRank'].head(5)
                ax.bar(languages, popularity, color = 'lightblue')
                plt.xticks(rotation = 45)
                plt.title('Popularidad de lenguajes de programación')
                plt.xlabel('Lenguaje')
                plt.ylabel('Popularidad')                
                st.pyplot(fig)
                plt.close()

            # 4. Visualizaciones con Seaborn
            with st.container():
                col1, col2 = st.columns(2)
                with col1:                  
                    st.subheader("Gráfico de violín")
                    fig, ax = plt.subplots(figsize = (8, 6))
                    sns.violinplot(data = iris_df, x = 'species', y = 'sepal_length', color = 'green')
                    plt.xticks(rotation = 45)
                    plt.title('Distribución de longitud del Sépalo por Especie')
                    st.pyplot(fig)
                    plt.close()
                
                with col2: 
                    st.subheader("Gráfico de cajas")
                    fig, ax = plt.subplots(figsize = (8, 6))
                    sns.boxplot(data = iris_df, x = 'species', y = 'sepal_length')                    
                    plt.xticks(rotation = 45)
                    plt.title('Popularidad de lenguajes de programación')
                    st.pyplot(fig)
                    plt.close()

                # 5. Visualizaciones Interactivas con Plotly
                st.header("Visualizaciones interactivas con Plotly")
                with st.container():
                    # Gráfico de línea interactiva
                    fig = px.line(prog_df.head(10),
                            x = 'title',
                            y = 'languageRank',
                            title = 'Tendencia de Popularidad',
                            markers = True)
                    st.plotly_chart(fig, use_container_width = True)

                with st.container():
                    # Gráfico de línea torta
                    fig = px.pie(prog_df.head(10),
                            values = 'languageRank',
                            names = 'title',
                            title = 'Distribución de Popularidad')
                    st.plotly_chart(fig, use_container_width = True)

                # 6. Selección interactiva del dataset
                st.header("Sección interactiva")

                # Selector de dataset
                dataset_choice = st.radio(
                "Seleccione el dataset",
                ["Lenguajes de Programación", "Iris Dataset"]
                )

                if dataset_choice == "Lenguajes de Programación":
                    df = prog_df
                else:
                    df= iris_df

                # Selector de visualización
                chart_type = st.selectbox(
                    "Selecciona el tipo de gráfico",
                    ["Barras", "Dispersión", "Línea"]
                )

                # Selectores de datos
                x_axis = st.selectbox("Selecciona el eje X", df.columns)
                y_axis = st.selectbox("Selecciona el eje Y", df.columns)

                # Generar el gráfico seleccionado
                if chart_type == "Barras":
                    fig = px.bar(df, x = x_axis, y = y_axis)
                elif chart_type == "Dispersión":
                    fig = px.scatter(df, x= x_axis, y = y_axis)
                else:
                    fig = px.line(df, x = x_axis, y = y_axis)

                st.plotly_chart(fig, use_container_with = True)

                # Footer
                st.markdown("Ejemplo de dashboard con Stramlit")
except Exception as e:
        st.error(f"Error al cargar datos: {str(e)}")
        st.error(f"Por favor, verifique que los archivos existan en la carpeta data")
