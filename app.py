import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración visual
st.set_page_config(page_title="Minkadev Proyectos", layout="wide")
st.title("🚀 Visualizador de Proyectos Minkadev")

# Cargar el archivo que exportaste
try:
    df = pd.read_csv("datos.csv")
    
    # Filtros automáticos en la barra lateral
    st.sidebar.header("Filtros del Reporte")
    for col in df.columns[:3]: # Filtra por las primeras 3 columnas automáticamente
        seleccion = st.sidebar.multiselect(f"Filtrar por {col}", df[col].unique())
        if seleccion:
            df = df[df[col].isin(seleccion)]

    # Mostrar la tabla
    st.subheader("📋 Detalle de la Información")
    st.dataframe(df, use_container_width=True)

    # Si hay coordenadas, mostrar mapa
    st.subheader("📍 Mapa de Proyectos")
    # Streamlit busca columnas llamadas 'lat' o 'latitude' y 'lon' o 'longitude'
    st.map(df)

except Exception as e:
    st.error("Asegúrate de que el archivo 'datos.csv' esté en la misma carpeta que este script.")