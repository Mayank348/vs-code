class rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth

    def calc(self):
        print(f"{self.length} * {self.breadth}")

a=rectangle(5,6)
a.calc()