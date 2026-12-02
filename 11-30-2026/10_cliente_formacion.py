"""cliente formación:
Aplicación python basada en STREAMLIT que permite dar de alta nuevos estudiantes, hacer busquedas por rango de calificaciones y 
mostrar un grafico de barras con las medias de cada curso.

Basado en la FUNCIONALIDAD (clases y funciones) DEL EJERCICO 09 del módulo/repositorio "Python web",
que a su vez DEPENDE de la base de datos del EJERCICIO 06, del 11-26. 
Para que este streamlit funcione, uvicorn debe estar sirviendo desde terminal, los main del ejercicio 6 y 9.

Como ayuda visual para el dashboard de streamlit, referenciarse en el EJERCICIO 29
del módulo/repositorio "Ejercicios de Persistencia de Datos" (11-19-26). 
"""
import httpx as http
import streamlit as st
import matplotlib.pyplot as plt

tab1,tab2,tab3=st.tabs(["Nuevo estudiante","Buscar por rango","Información cursos"])
url="http://localhost:9000/"
with tab1:
    
    nombre=st.text_input("Nombre del estudiante:")
    curso=st.text_input("Curso:")
    email=st.text_input("Email del estudiante:")
    calificacion=st.number_input("Calificación:")
    if st.button("Guardar estudiante"):
        try:
            json={"nombre":nombre,"curso":curso,"email":email,"calificacion":calificacion}
            print(json)
            resp=http.post(url+"estudiantes",json=json)
            resp.raise_for_status()
            
            st.toast(f"Estudiante {nombre} añadido")
        except http.HTTPStatusError as e:
            print(e)
            st.toast(f"Error no se pudo añadir a {nombre}")
with tab2:
    
    nota_minima=st.number_input("Nota mínima: ")
    nota_maxima=st.number_input("Nota máxima: ")
    if st.button("Ver estudiantes"):
        resp=http.get(f"{url}estudiantes/{nota_minima}/{nota_maxima}")
        st.table(resp.json())

with tab3:
    
    resp=http.get(url+"info")
    plt.bar([a["curso"] for a in resp.json()], [a["media"] for a in resp.json()]) 
    plt.title("Nota media por curso") 
    plt.xlabel("Curso") 
    plt.ylabel("Nota media") 
    plt.ylim(0,10)
    plt.legend()
    plt.grid(True)
    st.pyplot(plt)