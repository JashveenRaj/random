class employee:

    amt_raise = 1.04  # Class Variable - 4%

    def __init__(self,name,age,salary):
        self.name = name
        self.age = age
        self.salary = salary

    def employee_print(self):
        return "Employee name: " + self.name + " Age: " + str(self.age)

    def apply_raise(self):
        return "Salary raised: " + str(int(self.salary * self.amt_raise))

emp1 = employee("Jashveenraj",31,12000)
emp1.amt_raise = 1.06
emp2 = employee("Lakshmipathy",42,13000)

print(emp1.employee_print(), emp1.apply_raise())
print(emp2.employee_print(), emp2.apply_raise())

# Class variable is accessible by the class and all the instances of the class
# Python will first check on instance level for that variable, if not assigned it'll find and apply
# class level variable. In abv example, emp1 takes instance variable (amt_raise = 1.06) because it's 
# assigned. Meanwhile emp2 takes class variable (amt_raise = 1.04) because it doesn't have anything else.