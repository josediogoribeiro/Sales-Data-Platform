from django.db import models

class Sales(models.Model):
    id = models.AutoField(primary_key=True)
    city = models.CharField(max_length=255, null=True, blank=True)
    state = models.CharField(max_length=255, null=True, blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    class Meta:
        db_table = "sales"

    def __str__(self):
        return f"ID: {self.id} - City: {self.city}, State: {self.state}, Lat: {self.latitude}, Lon: {self.longitude}"



class CityCoordinates(models.Model):
    city = models.CharField(max_length=255, primary_key=True)
    state = models.CharField(max_length=255, null=True, blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    class Meta:
        db_table = "city_coordinates"

    def __str__(self):
        return f"{self.city}, {self.state}: ({self.latitude}, {self.longitude})"


