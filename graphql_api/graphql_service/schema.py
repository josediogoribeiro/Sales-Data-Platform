import graphene
from graphene_django import DjangoObjectType
from .models import  Sales

class SalesType(DjangoObjectType):
    class Meta:
        model = Sales
        fields = '__all__'
class Query(graphene.ObjectType):

    query = graphene.List(SalesType, city=graphene.String())
    def resolve_query(self, info, city=None):
        if city:

          return  Sales.objects.filter(city__icontains=city)

        return Sales.objects.distinct('city')
class UpdateSales(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        latitude = graphene.Float()
        longitude = graphene.Float()

    sales = graphene.Field(SalesType)

    @staticmethod
    def mutate(root, info, id, latitude=None, longitude=None):
        try:

            sales = Sales.objects.get(pk=id)
            if latitude and longitude:
                sales.latitude = latitude
                sales.longitude = longitude

            sales.save()
            return UpdateSales(sales=sales)
        except Sales.DoesNotExist:
            raise Exception("Cliente não encontrado.")
class Mutation(graphene.ObjectType):
    updatesales = UpdateSales.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)


