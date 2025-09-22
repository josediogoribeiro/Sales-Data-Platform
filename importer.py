import pg8000
import xml.etree.ElementTree as ET
import settings
import logging
import requests
import time

logging.basicConfig(level=settings.LOG_LEVEL)
logger = logging.getLogger(__name__)

class DatabaseConnection:

    def __init__(self):
        self.conn = None
        self.cursor = None

    def connect(self):
        if not self.conn:
            try:
                logger.info("A conectar à base de dados PostgreSQL...")
                self.conn = pg8000.connect(
                    database=settings.DB_CONFIG["dbname"],
                    user=settings.DB_CONFIG["user"],
                    password=settings.DB_CONFIG["password"],
                    host=settings.DB_CONFIG["host"],
                    port=settings.DB_CONFIG["port"],
                )
                self.cursor = self.conn.cursor()
                logger.info("Conexão à base de dados bem-sucedida!")
            except Exception as e:
                logger.error(f"Erro ao conectar à base de dados: {e}")
                raise e

    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()

def create_city_coordinates_table(db):

    try:
        logger.info("Verificar ou criar a tabela city_coordinates...")
        db.cursor.execute("""
            CREATE TABLE IF NOT EXISTS city_coordinates (
                city VARCHAR(255) NOT NULL,
                state VARCHAR(255),
                latitude FLOAT,
                longitude FLOAT,
                PRIMARY KEY (city, state)
            );
        """)
        db.conn.commit()
        logger.info("Tabela city_coordinates pronta para uso.")
    except Exception as e:
        logger.error(f"Erro ao criar tabela city_coordinates: {e}")
        raise e



def get_lat_lon(city, state=None, db=None):

    try:

        db.cursor.execute("SELECT latitude, longitude FROM city_coordinates WHERE city = %s AND state = %s", (city, state))
        result = db.cursor.fetchone()
        if result:
            logger.info(f"Usar coordenadas da bd para a cidade: {city}")
            return result[0], result[1]


        base_url = "https://nominatim.openstreetmap.org/search"
        params = {
            "q": f"{city}, {state}" if state else city,
            "format": "json",
            "limit": 1
        }
        headers = {
            "User-Agent": "joseRibeiro/1.0 (zediogo01@gmail.com)"
        }
        response = requests.get(base_url, params=params, headers=headers)
        response.raise_for_status()

        data = response.json()
        if data:
            lat = float(data[0].get("lat"))
            lon = float(data[0].get("lon"))


            db.cursor.execute(
                "INSERT INTO city_coordinates (city, state, latitude, longitude) VALUES (%s, %s, %s, %s)",
                (city, state, lat, lon)
            )
            db.conn.commit()
            logger.info(f"Coordenadas inseridas na tabela city_coordinates: {city} - {lat}, {lon}")
            time.sleep(1)
            return lat, lon
        else:
            logger.warning(f"Nenhuma coordenada encontrada para a cidade: {city}")
            return None, None
    except Exception as e:
        logger.error(f"Erro ao obter coordenadas para {city}: {e}")
        return None, None

def import_sales_data_to_db():
    db = DatabaseConnection()
    try:
        db.connect()

        logger.info(f"A carregar dados XML de {settings.SALES_DATA_PATH}")
        tree = ET.parse(settings.SALES_DATA_PATH)
        root = tree.getroot()


        db.cursor.execute("""
            ALTER TABLE sales
            ADD COLUMN IF NOT EXISTS latitude FLOAT,
            ADD COLUMN IF NOT EXISTS longitude FLOAT;
        """)
        db.conn.commit()


        create_city_coordinates_table(db)

        insert_query = """
        INSERT INTO sales (
            category, product_name, city, state, postal_code, sales, customer_name, sale_date, quantity, latitude, longitude
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
        """

        for record in root.findall('Record'):
            category = record.findtext('Category', default=None)
            product_name = record.findtext('Product_Name', default=None)
            city = record.findtext('City', default=None)
            state = record.findtext('State', default=None)
            postal_code = record.findtext('Postal_Code', default=None)
            sales = record.findtext('Sales', default=None)
            customer_name = record.findtext('Customer_Name', default=None)
            sale_date = record.findtext('Sale_Date', default=None)
            quantity = record.findtext('Quantity', default=None)

            sales = float(sales) if sales else None
            quantity = int(quantity) if quantity else None


            latitude, longitude = get_lat_lon(city, state, db)


            try:
                db.cursor.execute(
                    insert_query,
                    (
                        category, product_name, city, state, postal_code, sales,
                        customer_name, sale_date, quantity, latitude, longitude
                    )
                )
                db.conn.commit()
                logger.info(f"Registo inserido: {product_name} - {city} - {sales}")
            except Exception as e:
                logger.error(f"Erro ao inserir registo para {city}: {e}")

    except Exception as e:
        logger.error(f"Erro ao importar dados para a base de dados: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    import_sales_data_to_db()
