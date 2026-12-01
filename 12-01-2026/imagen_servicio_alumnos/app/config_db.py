# Codigo de Antonio

from mysql.connector import pooling
import os

dbconfig = {
    "user": "root",
    "password": "root",
    "host": "localhost",
    "port":3306,
    "database": "alumnoscursos"
}
"""
    "password": os.getenv("PASS_DB"),
    "host": os.getenv("HOST_DB"),
"""
connection_pool = pooling.MySQLConnectionPool(
    pool_name="alumnos_pool",
    pool_size=5,
    **dbconfig
)
