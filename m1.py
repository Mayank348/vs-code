class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age


    def info(self):
        print(f"{self.name} and his age is {self.age}")


a= person("mayank","19")
a.info()

    
        