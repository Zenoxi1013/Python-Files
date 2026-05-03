class Citizen:
    def __init__(self,name,age,dob):
        self.citizen_name = name
        self.citizen_age = age
        self.citizen_dob = dob


    def add_citizen(self):
        print("Name : "+self.citizen_name) 
        print("Age : "+str(self.citizen_age)) 
        print("Date of Birth : "+self.citizen_dob) 

        print("Citizen Added ") 


Citizen1 = Citizen("Aadil",7,"16th November 2018")
Citizen1.add_citizen()

Citizen2 = Citizen("Aaric",12.8,"10th June 2013")
Citizen2.add_citizen()