from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import grpc
from django.conf import settings
from ..grpc import sales_pb2 as sales_pb2
from ..grpc import sales_pb2_grpc as sales_pb2_grpc
from ..serializers.sales_serializers import SalesRequestSerializer, SalesResponseSerializer



channel = grpc.insecure_channel(f"{settings.GRPC_HOST}:{settings.GRPC_PORT}")
grpc_stub = sales_pb2_grpc.SalesServiceStub(channel)

class SalesByCityView(APIView):
    def get(self, request):
        serializer = SalesRequestSerializer(data=request.query_params)
        if serializer.is_valid():
            city = serializer.validated_data.get('city')
            grpc_request = sales_pb2.SalesCityRequest(city=city)
            grpc_response = grpc_stub.GetSalesByCity(grpc_request)


            print(grpc_response.sales)

            serialized_data = SalesResponseSerializer(grpc_response.sales, many=True).data
            return Response(serialized_data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class SalesByCategoryView(APIView):
    def get(self, request):
        serializer = SalesRequestSerializer(data=request.query_params)
        if serializer.is_valid():
            category = serializer.validated_data.get('category')
            if not category:
                return Response({"error": "Category is required"}, status=status.HTTP_400_BAD_REQUEST)


            grpc_request = sales_pb2.SalesCategoryRequest(category=category)
            grpc_response = grpc_stub.GetSalesByCategory(grpc_request)


            serialized_data = SalesResponseSerializer(grpc_response.sales, many=True).data
            return Response(serialized_data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
