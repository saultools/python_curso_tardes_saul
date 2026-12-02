# Codigo de Antonio

from pydantic import BaseModel


class Alumno:
    def __init__(self,idAlumno,nombre,curso,email,nota):
        self.idAlumno=idAlumno
        self.nombre=nombre
        self.curso=curso
        self.email=email
        self.nota=nota
class Estudiante(BaseModel):
    nombre:str
    curso:str
    email:str
    calificacion:float

class Info_Curso:
    def __init__(self,curso,media):
        self.curso=curso
        self.media=media
    