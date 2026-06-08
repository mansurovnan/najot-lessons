class person:
    def __init__( self, first_name, last_name, year, phone_number):
        self.first_name = first_name
        self.last_name = last_name
        self.year = year
        self.phone_number = phone_number

    def get_info(self):
        return f"ism:{self.first_name}\n familiya:{self.last_name}\n tugilgan_yil: {self.year}\n telefon raqam:{self.phone_number} "    




p1 = person (first_name = "Samariddin", last_name ="xatamov", year = 2004, phone_number = 99999999)
print(p1.get_info())
