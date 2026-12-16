from .models import CarMake, CarModel

def initiate_cars():
    makes = [("NISSAN","Great cars. Japanese technology"),("Mercedes","Great cars. German technology"),("Audi","Great cars. German technology"),("Kia","Great cars. Korean technology"),("Toyota","Great cars. Japanese technology")]
    objs = [CarMake.objects.create(name=n, description=d) for n, d in makes]
    data = [("Pathfinder","SEDAN",0),("Qashqai","SUV",0),("XTRAIL","WAGON",0),("A-Class","SUV",1),("C-Class","SUV",1),("E-Class","SUV",1),("A4","SUV",2),("A5","SUV",2),("A6","SUV",2),("Sorrento","SUV",3),("Carnival","SUV",3),("Cerato","SEDAN",3),("Corolla","SEDAN",4),("Camry","SEDAN",4),("Kluger","SUV",4)]
    for name, t, i in data:
        CarModel.objects.create(name=name, car_make=objs[i], type=t, year=2023, dealer_id=1)
