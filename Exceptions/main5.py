dictionary = {"ps5" : "controller",
              "Pc": "keyboard",
              "Nintendo": "joy-con"}

try :
    print(dictionary["xbox"])

except KeyError:
    print("This Key is not present in the dictionary!")    