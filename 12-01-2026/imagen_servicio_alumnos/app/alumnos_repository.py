# Codigo de Antonio

from alumnos_model import Alumno
from config_db import connection_pool
class AlumnoRepository:
    def save(self,alumno:Alumno):
        sql="insert into alumnos (nombre,curso,nota,email) values(%s,%s,%s,%s)"
        con=connection_pool.get_connection()
        cursor=con.cursor()
        cursor.execute(sql,(alumno.nombre,
                            alumno.curso,
                            alumno.nota,
                            alumno.email))
        alumno.idAlumno=cursor.lastrowid
        con.commit()
        con.close()
        return alumno
    def find_all(self):
        sql="select * from alumnos"
        con=connection_pool.get_connection()
        cursor=con.cursor(dictionary=True)
        cursor.execute(sql)
        alumnos=cursor.fetchall()
        con.close()
        return alumnos
    def find_by_email_and_curso(self,email:str,curso:str):
        sql="select * from alumnos where email=%s and curso=%s"
        con=connection_pool.get_connection()
        cursor=con.cursor(dictionary=True)
        cursor.execute(sql,(email,curso))
        alumno=cursor.fetchone()
        con.close()
        return alumno
    def find_by_curso(self,curso:str):
            sql="select * from alumnos where curso=%s"
            con=connection_pool.get_connection()
            cursor=con.cursor(dictionary=True)
            cursor.execute(sql,(curso,))
            alumnos=cursor.fetchall()
            con.close()
            return alumnos
    """
    def find_by_email(self,email:str):
        sql="select * from alumnos where email=%s"
        con=connection_pool.get_connection()
        cursor=con.cursor(dictionary=True)
        cursor.execute(sql,(email,))
        alumno=cursor.fetchone()
        con.close()
        return alumno
    def delete_by_email(self,email:str):
        sql="delete from alumnos where email=%s"
        con=connection_pool.get_connection()
        cursor=con.cursor()
        cursor.execute(sql,(email,))
        con.commit()
        con.close()
    """
    # funciones de gptina (me fallaba la función de API "DELETE, por que connection_pool no cerraba bien")
    def find_by_email(self, email: str):
        con = connection_pool.get_connection()
        cursor = None
        try:
            cursor = con.cursor(dictionary=True, buffered=True)
            cursor.execute(
                "SELECT * FROM alumnos WHERE email = %s",
                (email,)
            )
            return cursor.fetchone()
        finally:
            if cursor is not None:
                cursor.close()
            con.close()
    def delete_by_email(self, email: str):
        con = connection_pool.get_connection()
        cursor = None

        try:
            cursor = con.cursor()
            cursor.execute(
                "DELETE FROM alumnos WHERE email = %s",
                (email,)
            )
            con.commit()
        except Exception:
            con.rollback()
            raise
        finally:
            if cursor is not None:
                cursor.close()
            con.close()
