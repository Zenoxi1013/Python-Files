class Citizen:
    def __init__(self,name,age,dob,id_number):
        self.citizen_name = name
        self.citizen_age = age
        self.citizen_dob = dob
        self.citizen_id = id_number

    def add_citizen(self):
        print("Name : "+self.citizen_name) 
        print("Age : "+str(self.citizen_age)) 
        print("Date of Birth : "+self.citizen_dob) 
        print("Citizen Id : "+self.citizen_id)
        print("Citizen Added ") 


Citizen1 = Citizen("Peter",8,"19th October 2012","0198")
Citizen1.add_citizen()

Citizen2 = Citizen("Sophia",10,"19th October 2010","0067")
Citizen2.add_citizen()