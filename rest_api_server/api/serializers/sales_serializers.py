

from rest_framework import serializers

class SalesRequestSerializer(serializers.Serializer):

    city = serializers.CharField(required=False, allow_blank=True, max_length=255)
    state = serializers.CharField(required=False, allow_blank=True, max_length=255)
    postal_code = serializers.CharField(required=False, allow_blank=True, max_length=20)
    category = serializers.CharField(required=False, allow_blank=True, max_length=255)
    product_name = serializers.CharField(required=False, allow_blank=True, max_length=255)
    min_value = serializers.FloatField(required=False, allow_null=True)
    min_quantity = serializers.IntegerField(required=False, allow_null=True)
    ascending = serializers.BooleanField(required=False, default=True)

class SalesResponseSerializer(serializers.Serializer):

    category = serializers.CharField(max_length=255)
    product_name = serializers.CharField(max_length=255)
    city = serializers.CharField(max_length=255)
    state = serializers.CharField(max_length=255)
    postal_code = serializers.CharField(max_length=20)
    sale_value = serializers.FloatField()
    seller_name = serializers.CharField(max_length=255)
    sale_date = serializers.CharField()
    quantity = serializers.IntegerField()
