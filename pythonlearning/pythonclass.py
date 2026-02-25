class PythonClass:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        #print(self.name)  # This will raise an AttributeError
        #print(self.age)   # This will raise an AttributeError 

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")   
        print(f"My Name is {self.name}") 


myclass = PythonClass("Vijay", 36)
#print(myclass.name)        
#print(myclass.age)
myclass.display_info()

