import math
class Locality:
    def __init__(self, name, locality_coefficient):
        self.name = name
        self.locality_coefficient = locality_coefficient

class Property:
    def __init__(self, locality: Locality):
        self.locality = locality

class Estate(Property):
    estate_type_coeff = {
        "land":0.85,
        "building_site":9,
        "forrest":0.35,
        "garden":2}       

    def __init__(self, locality: Locality, estate_type:str, area:int):
        super().__init__(locality)
        self.estate_type = estate_type
        self.area = area

    def calculate_tax_1(self) -> int:
        estate_coefficient = self.estate_type_coeff.get(self.estate_type, 0)
        tax = math.ceil(self.area * estate_coefficient * self.locality.locality_coefficient)
        return f"Za pozemek o ploše {self.area} metrů čtverečních v lokalitě s místním koeficientem {self.locality.locality_coefficient} zaplatíte daň ve výši {tax} Kč."
    
locality_1 = Locality("Šumava", 2)
property_1 = Estate(locality = locality_1, estate_type="forrest", area=500) 
print(property_1.calculate_tax_1())


class Residence(Property):
        def __init__(self, locality: Locality, area, commercial, estate_type):
            super().__init__(locality)
            self.area = area
            self.commercial = commercial
            self.estate_type = estate_type

        def calculate_tax_2(self):
             tax = self.area * self.locality.locality_coefficient * 15
             if self.commercial:
                 tax *= 2
             return f"{self.estate_type} o ploše {self.area} metrů čtverečních v lokalitě {self.locality.name} s koeficientem {self.locality.locality_coefficient}. Daň z této nemovitosti je {tax} Kč."
    
locality_2 = Locality("Ostrava", 3)
property_2 = Residence(locality=locality_2, area = 60, commercial=False, estate_type="Byt")
print(property_2.calculate_tax_2())

property_3 = Residence(locality=locality_2, area=60, commercial=True, estate_type="Byt k podnikání")
print(property_3.calculate_tax_2())

locality_3 = Locality("Manětín", 0.8)
zemedelsky_pozemek_1 = Estate(locality=locality_3, estate_type="land", area=900)
print(zemedelsky_pozemek_1.calculate_tax_1())

dum = Residence(locality=locality_3, area=120, commercial=False, estate_type="Dům")
print(dum.calculate_tax_2())

locality_4 = Locality("Brno", 3)
kancelar = Residence(locality=locality_4, area = 90, commercial=True, estate_type="Kancelář")
print(kancelar.calculate_tax_2())

