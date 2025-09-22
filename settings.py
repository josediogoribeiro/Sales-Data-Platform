
import os

IS_RUNNING_IN_DOCKER = os.getenv('RUNNING_IN_DOCKER', 'false').lower() == 'true'

GRPC_SERVER_PORT = os.getenv('GRPC_SERVER_PORT', '50052' if not IS_RUNNING_IN_DOCKER else '50051')

MAX_WORKERS = int(os.getenv('MAX_WORKERS', '10'))

SALES_DATA_PATH = os.getenv('MEDIA_PATH', f"{os.getcwd()}/output/sales.xml")

LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

DB_CONFIG = {
    "dbname": os.getenv("DBNAME", "mydatabase"),
    "user": os.getenv("DBUSERNAME", "myuser"),
    "password": os.getenv("DBPASSWORD", "mypassword"),
    "host": os.getenv("DBHOST", "localhost"),
    "port": int(os.getenv("DBPORT", "5432")),
}





