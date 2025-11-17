class Employee:
    
    raise_amount = 1.05
    num_of_employees = 0
    
    def __init__(self, fname, lname, salary):
        self.fname = fname
        self.lname = lname
        self.salary = salary
        # self.email = fname + '.' + lname + '@company.com'
        Employee.num_of_employees += 1
    
    # these are the methods which operates on the instance variables
    @property
    def fullname(self):
        return f"{self.fname} {self.lname}"
    
    def apply_raise(self):
        self.salary = int(self.salary * self.raise_amount)
        
    # if we want to create methods which operates on class variables, we use classmethod decorator
    @classmethod
    def set_raise_amount(cls, amount):
        cls.raise_amount = amount
    # we also use class methods as alternative constructors here in this example
    @classmethod 
    def from_string(cls, emp_str):
        fname, lname, salary = emp_str.split('-')
        return cls(fname, lname, int(salary))
    
    # Static methods don't operate on instance or class variables
    @staticmethod
    def is_workday(day):
        if day.weekday() in (5, 6):
            return False
        return True
    
    # Now we will writer Magic/Dunder methods (__init__) is one of them 
    def __repr__(self):
        return f"Employee('{self.fname}', '{self.lname}', '{self.salary})"
    
    def __str__(self):
        return f"Name: {self.fname} {self.lname} \nEmail: {self.email}"
    
    # For defining a function and then accessing it like a property without braces we need to use property decorator
    @property
    def email(self):
        return f"{self.fname}.{self.lname}@company.com"
    
    @fullname.setter
    def fullname(self, name):
        first, last = name.split(' ')
        self.first = first
        self.last = last

class Developer(Employee):
    def __init__(self, fname, lname, salary, prog_lang):
        super().__init__(fname, lname, salary)
        self.prog_lang = prog_lang
    

class Manager(Employee):
    def __init__(self, fname, lname, salary, employees=None):
        super().__init__(fname, lname, salary)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees
    
    def add_emp(self, employee):
        if employee not in self.employees:
            self.employees.append(employee)
    
    def rem_emp(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)
    
    def print_emps(self):
        for emp in self.employees:
            print('-->', emp.fullname)
    
    


print("Number of Employees before creating instances: ", Employee.num_of_employees)
emp1 = Employee('John', 'Doe', 50000);
emp2 = Employee('Jane', 'Smith', 60000);

print(emp1.email)
print(emp2.email)
print(emp1.fullname)
print(emp2.fullname)

print("Working on the Class Variables:")
print(Employee.raise_amount)
print(emp1.raise_amount)
emp1.raise_amount = 1.10
print("After Modifying emp1's raise_amount:")
print(Employee.raise_amount)
print(emp1.raise_amount)
print("It changes the instance variable, not the class variable.")
emp1.apply_raise()
print("Raise Applied: ",emp1.salary)
print("Total Employees: ", Employee.num_of_employees)

Employee.set_raise_amount(1.08)
print("After using class method to change raise amount:")
print(Employee.raise_amount)
print(emp2.raise_amount)

# Regular vs Class vs Static Methods
# Regular methods take self or the instance as the first parameter
# Class methods take class as the first parameter
# Static methods don't take self or cls as the first parameter

emp_str_1 = 'Alice-Wonderland-70000'
emp_str_2 = 'Bob-Builder-80000'
new_emp1 = Employee.from_string(emp_str_1)
new_emp2 = Employee.from_string(emp_str_2)
print(new_emp1.email)
print(new_emp2.salary)

import datetime
my_date = datetime.date(2025, 11, 13)
print(Employee.is_workday(my_date))


print("Working on Inheritance: --> ")

dev = Developer('Ali', 'Hassan', '200000', 'PHP')
manager = Manager('Zafar', 'Iqbal', '1000000', [emp1])

print(dev.prog_lang)

manager.add_emp(emp2)
manager.print_emps()
print("Removing")
manager.rem_emp(emp1)
manager.print_emps()

print(emp1)


emp1.fullname = 'Ali hasan'

print(emp1.first)
print(emp1.last)