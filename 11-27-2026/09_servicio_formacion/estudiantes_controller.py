# Codigo de Antonio

from typing import List
from fastapi import APIRouter, HTTPException,Response
from formacion_service import Formacion_Service
from estudiantes_model import Estudiante

router=APIRouter()
estudiante_service=Formacion_Service()

@router.get(path="/estudiantes/{min}/{max}",response_model=List[Estudiante]) # GET http://localhost:9000/estudiantes/0.0/10000/
def estudiantes_nota(min:float,max:float):
    return estudiante_service.buscar_por_rango(min,max)

@router.post(path="/estudiantes",response_model=Estudiante) # POST http://localhost:9000/estudiantes/
def nuevo_estudiante(estudiante:Estudiante,response:Response):
    if(estudiante_service.alta_estudiante(estudiante)):
        response.status_code=201
        return estudiante
    raise HTTPException(status_code=409,detail="Los datos del estudiante no son válidos")
"""Json a mandar en el body del POST: 
    {
        "nombre":"aa-prueba",
        "curso":"aa-curso",
        "email":"aa-@gmail.com",
        "calificacion":0.1
    }
"""
@router.get(path="/info") # GET http://localhost:9000/info
def informacion_cursos():
    return estudiante_service.obtener_datos()
# usar POSTMAN Community Edition para testear los fastAPI endpoints.