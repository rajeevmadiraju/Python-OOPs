class employee:
    def __init__(self):
        self.id = 123
        self.salary = 75000
        self.designation = "SDE"

    def travel(self, destination):
        print(f"Employee is traveling to {destination}")



sam = employee()

sam.travel("Kerala")
print(type(sam))