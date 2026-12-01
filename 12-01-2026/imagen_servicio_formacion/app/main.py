"""Crear el servicio de formación. que expondrá los siguientes recursos o endpoints:
-Nuevo etudiante: Recibe los datos de un estudiante y lo da de alta
a través del servicio de alumnos. Si no puede darse de alta devolverá un 409.

-Estudiantes por rango de notas. Recibe dos prámetros: nota mínima y nota máxima, y devuelve la lista de estudiantes
en ese rango de notas.

Consideraciones: un estudiante se caracteriza por: nombre, curso, calificacion y email """

# Codigo de Antonio

from fastapi import FastAPI
import estudiantes_controller

app=FastAPI()

app.include_router(estudiantes_controller.router)

# uvicorn main:app --reload --port 9000 (terminal pip con .venv, acuerdate de estar en el /path correcto)
# Este ejercicio depende de los servicios API del ejercicio 6 de Python_web (tiene que estar activo en otra terminal paralela, en el puerto 8000): 
# ver ejercicio 7 del 11-26-2026: "main.py"