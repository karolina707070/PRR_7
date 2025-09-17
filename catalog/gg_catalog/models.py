from django.db import models

# Определение класса модели Catalog
class Catalog(models.Model):
    type = models.CharField(max_length=100)  # Поле типа недвижимости
    address = models.CharField(max_length=100)  # Поле адреса
    square = models.DecimalField(max_digits=10, decimal_places=2) # Поле площади
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Поле цены
    rooms = models.IntegerField() # Поле количества комнат
    def __str__(self):  # Метод для строкового представления объекта
        return self.type