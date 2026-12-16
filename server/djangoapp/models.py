# Uncomment the following imports before adding the Model code

# from django.db import models
# from django.utils.timezone import now
# from django.core.validators import MaxValueValidator, MinValueValidator


# Create your models here.

# <HINT> Create a Car Make model `class CarMake(models.Model)`:
# - Name
# - Description
# - Any other fields you would like to include in car make model
# - __str__ method to print a car make object


# <HINT> Create a Car Model model `class CarModel(models.Model):`:
# - Many-To-One relationship to Car Make model (One Car Make has many
# Car Models, using ForeignKey field)
# - Name
# - Type (CharField with a choices argument to provide limited choices
# such as Sedan, SUV, WAGON, etc.)
# - Year (IntegerField) with min value 2015 and max value 2023
# - Any other fields you would like to include in car model
# - __str__ method to print a car make object

from django.db import models as m2

class CarMake(m2.Model):
    name = m2.CharField(max_length=100)
    description = m2.TextField()
    def __str__(self):
        return self.name

class CarModel(m2.Model):
    car_make = m2.ForeignKey(CarMake, on_delete=m2.CASCADE)
    name = m2.CharField(max_length=100)
    type = m2.CharField(max_length=10, choices=[('SEDAN','Sedan'),('SUV','SUV'),('WAGON','Wagon')], default='SUV')
    year = m2.IntegerField(default=2023)
    dealer_id = m2.IntegerField(default=1)
    def __str__(self):
        return self.name
