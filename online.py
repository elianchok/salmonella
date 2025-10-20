import streamlit as st
import pandas as pd

st.title("Detector de Salmonella (versión web)")

archivo = st.file_uploader("Subí una muestra (.xlsx)", type=["xlsx", "xls"])

if archivo:
    df = pd.read_excel(archivo, skiprows=2)
    st.write("Vista previa del archivo:", df.head())

    if ((df["m/z"] >= 6032) & (df["m/z"] <= 6038)).any():
        st.success("Compatible con *Salmonella Enteritidis*")
    elif ((df["m/z"] >= 7091) & (df["m/z"] <= 7101)).any():
        st.success("Compatible con *S. Typhimurium / 4,[5],12:i:-*")
    elif ((df["m/z"] >= 5708) & (df["m/z"] <= 5715)).any():
        st.success("Compatible con *S. Typhi*")
    else:
        st.warning("No se detectan biomarcadores conocidos.")
