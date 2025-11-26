class Employee:
    def get_details(self):
        return "Employee details"

class Manager(Employee):
    def __init__(self, dept):
        self.dept = dept
    def get_details(self):
        return f"Manager, Department: {self.dept}"

class Developer(Employee):
    def __init__(self, lang):
        self.lang = lang
    def get_details(self):
        return f"Developer, Language: {self.lang}"

employees = [Manager("HR"), Developer("Python"), Developer("Mern Stack")]
for emp in employees:
    print(emp.get_details())
