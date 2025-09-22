import grpc
from concurrent import futures
import sales_pb2
import sales_pb2_grpc
import xml.etree.ElementTree as ET
from lxml import etree
import settings
import logging

logging.basicConfig(level=settings.LOG_LEVEL)
logger = logging.getLogger(__name__)

def load_sales_data():
    logger.info(f"Obter dados XML de {settings.SALES_DATA_PATH}")
    tree = ET.parse(settings.SALES_DATA_PATH)
    root = tree.getroot()
    return root

class SalesService(sales_pb2_grpc.SalesServiceServicer):

    def __init__(self):
        self.sales_data = load_sales_data()
        self.tree = etree.parse(settings.SALES_DATA_PATH)

    def extract_sales_from_elements(self, elements):
        results = []
        for record in elements:
            sale = sales_pb2.Sales()
            for child in record:
                if child.tag == 'Category':
                    sale.category = child.text
                elif child.tag == 'Product_Name':
                    sale.product_name = child.text
                elif child.tag == 'City':
                    sale.city = child.text
                elif child.tag == 'State':
                    sale.state = child.text
                elif child.tag == 'Postal_Code':
                    sale.postal_code = child.text
                elif child.tag == 'Sales':
                    sale.sale_value = float(child.text)
                elif child.tag == 'Customer_Name':
                    sale.seller_name = child.text
                elif child.tag == 'Sale_Date':
                    sale.sale_date = child.text
                elif child.tag == 'Quantity':
                    sale.quantity = int(child.text)
            results.append(sale)
        return results

    def get_sales(self, filter_func):
        result = []
        for record in self.sales_data.findall('Record'):
            sale = sales_pb2.Sales()
            for child in record:
                if child.tag == 'Category':
                    sale.category = child.text
                elif child.tag == 'Product_Name':
                    sale.product_name = child.text
                elif child.tag == 'City':
                    sale.city = child.text
                elif child.tag == 'State':
                    sale.state = child.text
                elif child.tag == 'Postal_Code':
                    sale.postal_code = child.text
                elif child.tag == 'Sales':
                    sale.sale_value = float(child.text)
                elif child.tag == 'Customer_Name':
                    sale.seller_name = child.text
                elif child.tag == 'Sale_Date':
                    sale.sale_date = child.text
                elif child.tag == 'Quantity':
                    sale.quantity = int(child.text)

            if filter_func(sale):
                result.append(sale)
        return result

    def GetSalesByCity(self, request, context):
        result = self.get_sales(lambda sale: sale.city == request.city)
        return sales_pb2.SalesListResponse(sales=result)

    def GetSalesByState(self, request, context):
        result = self.get_sales(lambda sale: sale.state == request.state)
        return sales_pb2.SalesListResponse(sales=result)

    def GetSalesByPostalCode(self, request, context):
        result = self.get_sales(lambda sale: sale.postal_code == request.postal_code)
        return sales_pb2.SalesListResponse(sales=result)

    def GetSalesByCategory(self, request, context):
        result = self.get_sales(lambda sale: sale.category == request.category)
        return sales_pb2.SalesListResponse(sales=result)

    def GetSalesByProductName(self, request, context):
        result = self.get_sales(lambda sale: request.product_name.lower() in sale.product_name.lower() and sale.quantity >= request.min_quantity)
        return sales_pb2.SalesListResponse(sales=result)

    def GetSalesByMinValue(self, request, context):
        result = self.get_sales(lambda sale: sale.sale_value >= request.min_value and sale.quantity >= request.min_quantity)
        return sales_pb2.SalesListResponse(sales=result)

    def ExecuteXPathQuery(self, request, context):
        try:
            results = self.tree.xpath(request.query)
            extracted = self.extract_sales_from_elements(results)
            return sales_pb2.SalesListResponse(sales=extracted)
        except etree.XMLSyntaxError as e:
            return sales_pb2.SalesListResponse(sales=[sales_pb2.Sales(product_name=f"Erro na consulta XPath: {str(e)}")])



    def SearchByText(self, request, context):

        query = f"//Record[contains(translate(Product_Name, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{request.text.lower()}')]"
        elements = self.tree.xpath(query)
        extracted = self.extract_sales_from_elements(elements)
        return sales_pb2.SalesListResponse(sales=extracted)

    def GetSalesGroupedByCategory(self, request, context):
        elements = self.tree.xpath("//Record")
        extracted = self.extract_sales_from_elements(elements)
        category_totals = {}
        for sale in extracted:
            category_totals.setdefault(sale.category, 0)
            category_totals[sale.category] += sale.sale_value

        category_sales_list = [
            sales_pb2.CategorySales(category=cat, total_sales=val)
            for cat, val in category_totals.items()
        ]
        return sales_pb2.GroupedSalesResponse(category_sales=category_sales_list)

    def GetSalesOrderedByValue(self, request, context):
        elements = self.tree.xpath("//Record")
        extracted = self.extract_sales_from_elements(elements)
        extracted.sort(key=lambda s: s.sale_value, reverse=not request.ascending)
        return sales_pb2.SalesListResponse(sales=extracted)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=settings.MAX_WORKERS))
    sales_pb2_grpc.add_SalesServiceServicer_to_server(SalesService(), server)
    server.add_insecure_port(f"[::]:{settings.GRPC_SERVER_PORT}")
    logger.info(f"Servidor gRPC em execução na porta {settings.GRPC_SERVER_PORT}...")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
