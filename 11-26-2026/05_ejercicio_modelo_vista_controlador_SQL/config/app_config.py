from mysql.connector import pooling

dbconfig = {
    "user": "root",
    "password": "root",
    "host": "localhost",
    "port":3306,
    "database": "libros"
}

connection_pool = pooling.MySQLConnectionPool(
    pool_name="alumnos_pool",
    pool_size=5,
    **dbconfig
)

# Codigo de Antonio

from mysql.connector import pooling

dbconfig = {
    "user": "root",
    "password": "root",
    "host": "localhost",
    "port":3306,
    "database": "libros"
}

connection_pool = pooling.MySQLConnectionPool(
    pool_name="libros_pool",
    pool_size=5,
    **dbconfig
)
