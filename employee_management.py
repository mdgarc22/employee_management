# create Employee class
class Employee:
    # init method
    def __init__(self, name, eid):
        self.__name = name
        self.__eid = eid

    # getter method for name
    @property
    def name(self):
        return self.__name.capitalize()

    # setter for name
    @name.setter
    def name(self, name):
        if name.isalpha():
            self.__name = name
        else:
            self.__name = 'Unknown'

    # getter for eid
    @property
    def eid(self):
        # or {:0>4}
        # zfill will fill left
        return self.__eid.zfill(4)

    # setter for eid
    @eid.setter
    def eid(self, eid):
        if len(eid) > 0:
            self.__eid = eid
        else:
            self.__eid = '9999'

    # str method formatted
    def __str__(self):
        return f'{self.__eid}: {self.__name}'


# create employee inherited manager class
class Manager(Employee):
    # create init function
    # call super function to access employee init functino
    # declare empty subordinate list for manager
    def __init__(self, name, eid):
        super().__init__(name, eid)
        self.subordinates = []

    # create add_subordinate method
    # create employee object and pass arguments to initialize and set properties
    # append new employee object to managers subordinates list
    def add_subordinate(self):
        name = input('Enter subordinate name: ')
        eid = input('Enter subordinate id: ')
        subordinate = Employee(name, eid)
        subordinate.name = name
        subordinate.eid = eid
        self.subordinates.append(subordinate)

    # create print_subordinate method
    # format print statement accordingly
    def print_subordinates(self):
        print(f"\t{self.name}'s Employees")
        for sub in self.subordinates:
            print(f'\t{sub.eid}: {sub.name}')


# create add_employee function
def add_employee():
    name = input('Enter Name: ')
    eid = input('Enter id: ')
    mngr = input('Is the employee a manager? (Y/N): ').casefold()
    # if else statements for user input
    # if manager create manager object and pass arguments into properties
    # for manager ask user amount of subordinates and loop add_subordinate method
    if mngr == 'y':
        manager = Manager(name, eid)
        manager.name = name
        manager.eid = eid
        count = int(input('How many subordinates? '))
        for c in range(count):
            manager.add_subordinate()
        return manager
    # if employee create object and pass arguments into properties
    elif mngr == 'n':
        employee = Employee(name, eid)
        employee.name = name
        employee.eid = eid
        return employee


def main():
    # declare employees empty list
    employees = []

    print(f'{"Employee Management System":^50}\n')
    print('Adding Employees... \n')
    # loop and break with appropriate user entry
    # append return string from add_employee method to employees list
    # ask user for more entries
    while True:
        employees.append(add_employee())
        more = input('Do you want to enter more? (Y/N): ').casefold()
        print()
        if more != 'y':
            break

    print("\nPrinting Employee List:")
    # print all employees in list
    for emp in employees:
        print(f'{emp.eid}: {emp.name}')
        # if object in class print
        if isinstance(emp, Manager):
            emp.print_subordinates()

# call main function


if __name__ == "__main__":
    main()
