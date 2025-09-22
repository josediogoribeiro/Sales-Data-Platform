import os
import grpc
import sales_pb2
import sales_pb2_grpc

def run():
    is_docker = os.getenv('RUNNING_IN_DOCKER', 'false').lower() == 'true'
    port = '50051' if is_docker else '50052'
    channel = grpc.insecure_channel(f'localhost:{port}')
    stub = sales_pb2_grpc.SalesServiceStub(channel)

    while True:
        print("Menu:")
        print("1. Obter vendas por Cidade")
        print("2. Obter vendas por Estado")
        print("3. Obter vendas por Código Postal")
        print("4. Obter vendas por Categoria")
        print("5. Obter vendas por Nome do Produto")
        print("6. Obter vendas pelo Valor Mínimo da Venda")
        print("7. Executar consulta XPath")
        print("8. Pesquisa em texto (SearchByText)")
        print("9. Agrupamento por Categoria (GetSalesGroupedByCategory)")
        print("10. Ordenar por Valor de Venda (GetSalesOrderedByValue)")
        print("0. Sair")

        opcao = int(input("Escolha uma opção: "))

        if opcao == 0:
            break

        elif opcao == 1:
            cidade = input("Indique a cidade: ")
            request = sales_pb2.SalesCityRequest(city=cidade)
            resposta = stub.GetSalesByCity(request)
            for venda in resposta.sales:

                print(f"Categoria: {venda.category}, Produto: {venda.product_name}, Cidade: {venda.city}, Estado: {venda.state}, CEP: {venda.postal_code}, Valor: {venda.sale_value}, Vendedor: {venda.seller_name}, Data: {venda.sale_date}, Quantidade: {venda.quantity}")

        elif opcao == 2:
            estado = input("Indique o estado: ")
            request = sales_pb2.SalesStateRequest(state=estado)
            resposta = stub.GetSalesByState(request)
            for venda in resposta.sales:
                print(f"Categoria: {venda.category}, Produto: {venda.product_name}, Cidade: {venda.city}, Estado: {venda.state}, CEP: {venda.postal_code}, Valor: {venda.sale_value}, Vendedor: {venda.seller_name}, Data: {venda.sale_date}, Quantidade: {venda.quantity}")

        elif opcao == 3:
            codigo_postal = input("Indique o código postal: ")
            request = sales_pb2.SalesPostalCodeRequest(postal_code=codigo_postal)
            resposta = stub.GetSalesByPostalCode(request)
            for venda in resposta.sales:
                print(f"Categoria: {venda.category}, Produto: {venda.product_name}, Cidade: {venda.city}, Estado: {venda.state}, CEP: {venda.postal_code}, Valor: {venda.sale_value}, Vendedor: {venda.seller_name}, Data: {venda.sale_date}, Quantidade: {venda.quantity}")

        elif opcao == 4:
            categoria = input("Indique a categoria: ")
            request = sales_pb2.SalesCategoryRequest(category=categoria)
            resposta = stub.GetSalesByCategory(request)
            for venda in resposta.sales:

                print(f"Categoria: {venda.category}, Produto: {venda.product_name}, Cidade: {venda.city}, Estado: {venda.state}, CEP: {venda.postal_code}, Valor: {venda.sale_value}, Vendedor: {venda.seller_name}, Data: {venda.sale_date}, Quantidade: {venda.quantity}")

        elif opcao == 5:
            min_quantity = int(input("Introduza a quantidade mínima: "))
            nome_produto = input("Indique o nome do produto: ")
            request = sales_pb2.SalesProductNameRequest(product_name=nome_produto, min_quantity=min_quantity)
            resposta = stub.GetSalesByProductName(request)
            for venda in resposta.sales:
                print(f"Categoria: {venda.category}, Produto: {venda.product_name}, Cidade: {venda.city}, Estado: {venda.state}, CEP: {venda.postal_code}, Valor: {venda.sale_value}, Vendedor: {venda.seller_name}, Data: {venda.sale_date}, Quantidade: {venda.quantity}")

        elif opcao == 6:
            min_quantity = int(input("Introduza a quantidade mínima: "))
            valor_minimo = float(input("Indique o valor mínimo da venda: "))
            request = sales_pb2.SalesMinValueRequest(min_value=valor_minimo, min_quantity=min_quantity)
            resposta = stub.GetSalesByMinValue(request)
            for venda in resposta.sales:
                print(f"Categoria: {venda.category}, Produto: {venda.product_name}, Cidade: {venda.city}, Estado: {venda.state}, CEP: {venda.postal_code}, Valor: {venda.sale_value}, Vendedor: {venda.seller_name}, Data: {venda.sale_date}, Quantidade: {venda.quantity}")

        elif opcao == 7:
            xpath_query = input("Digite a consulta XPath: ")
            resposta = stub.ExecuteXPathQuery(sales_pb2.XPathQueryRequest(query=xpath_query))
            for venda in resposta.sales:
                print(f"Categoria: {venda.category}, Produto: {venda.product_name}, Cidade: {venda.city}, Estado: {venda.state}, CEP: {venda.postal_code}, Valor: {venda.sale_value}, Vendedor: {venda.seller_name}, Data: {venda.sale_date}, Quantidade: {venda.quantity}")

        elif opcao == 8:
            text = input("Texto a pesquisar no nome do produto: ")
            request = sales_pb2.SearchByTextRequest(text=text)
            resposta = stub.SearchByText(request)

            for venda in resposta.sales:
                print(f"Categoria: {venda.category}, Produto: {venda.product_name}, Cidade: {venda.city}, Estado: {venda.state}, CEP: {venda.postal_code}, Valor: {venda.sale_value}, Vendedor: {venda.seller_name}, Data: {venda.sale_date}, Quantidade: {venda.quantity}")

        elif opcao == 9:
            resposta = stub.GetSalesGroupedByCategory(sales_pb2.Empty())

            for cs in resposta.category_sales:
                print(f"Categoria: {cs.category}, Total de Vendas: {cs.total_sales}")

        elif opcao == 10:
            ascending = input("Ordenar de forma ascendente? (s/n): ").lower() == 's'
            request = sales_pb2.OrderByValueRequest(ascending=ascending)
            resposta = stub.GetSalesOrderedByValue(request)
            for venda in resposta.sales:
                print(f"Categoria: {venda.category}, Produto: {venda.product_name}, Cidade: {venda.city}, Estado: {venda.state}, CEP: {venda.postal_code}, Valor: {venda.sale_value}, Vendedor: {venda.seller_name}, Data: {venda.sale_date}, Quantidade: {venda.quantity}")

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == '__main__':
    run()
