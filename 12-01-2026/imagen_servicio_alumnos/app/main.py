"""Desarrollo API REST alumnos (con Streamlit)
1. Alta de alumno: Recibe los datos de un alumno y lo añade a la base de datos. El mismo email no puede aparecer dos veces en mismo curso. 
Devuelve el alumno añadido. Si no se pudo añadir error con codigo de estado 409.

2. Listado de alumnos. Devuelve todos los alumnos.
3. Alumnos por curso. A partir de un nombre de curso, devuelve todos los alumnos matriculados.
4. Eliminar por email. Elimina el alumno con dicho email. Devuelve el alumno eliminado.

Aclaración: El idAlumno no se proporciona al dar de alta un alumno. Se genera automáticamente.
"""

# Codigo de Antonio

from fastapi import FastAPI
import alumnos_controller
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   
    allow_methods=["*"],
    allow_headers=["*"],
) 

app.include_router(alumnos_controller.router)

# uvicorn main:app --reload --port 8000 (terminal pip con .venv, acuerdate de estar en el /path correcto)