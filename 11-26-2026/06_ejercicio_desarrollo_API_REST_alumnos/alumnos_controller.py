# Codigo de Antonio

from typing import List
from fastapi import APIRouter, HTTPException, Response
from alumnos_service import AlumnoService
from alumnos_model import Alumno
router=APIRouter()
alumno_service=AlumnoService()

@router.post(path="/alumnos",response_model=Alumno) # POST http://localhost:8000/alumnos/ 
def alta_alumno(alumno:Alumno,response:Response):
    if alumno_service.alta_alumno(alumno):
        response.status_code=201
        return alumno
    raise HTTPException(status_code=409,detail="alumno con ese email ya estaba en ese curso")
"""formato JSON a mandar en el cuerpo del POST
{
  "idAlumno": 222,
  "nombre": "string",
  "curso": "string",
  "nota": 0,
  "email": "string"
}
"""

@router.get(path="/alumnos",response_model=List[Alumno]) # GET http://localhost:8000/alumnos/
def todos_alumnos():
    return alumno_service.todos_alumnos()

@router.get(path="/alumnos/porcurso",response_model=List[Alumno]) # GET http://localhost:8001/alumnos/porcurso?curso=python
def alumnos_por_curso(curso:str):
    return alumno_service.alumnos_curso(curso)  

@router.delete(path="/alumnos",response_model=Alumno|None) # DELETE http://localhost:8000/alumnos
def eliminar_alumno(email:str):
    return alumno_service.eliminar_alumno(email) 

# usar POSTMAN Community Edition para testear los fastAPI endpoints.