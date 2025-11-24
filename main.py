import  re

class Student:
    def __init__(self, name, phone, age, email):
        self.name = name
        self.phone = phone
        self.age = age
        self.email = email


class Group:
    def __init__(self, title, profession):
        self.title = title
        self.profession = profession
        self.students = []

    def add_student(self):
        while True:
            name = input("name: ")
            if re.fullmatch(r"[A-Za-z\s]+", name):
                break
            print("Name should be only word")

        while True:
            phone = input("phone: ")
            if re.fullmatch(r"\d{9,12}", phone):
                break
            print("phone should be only number")

        while True:
            age = input("age: ")
            if re.fullmatch(r"\d{1,3}", age):
                break
            print("age should be only number")

        while True:
            email = input("email: ")
            if re.fullmatch(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", email):
                break
            print("Incorrect email")

        student = Student(name, phone, age, email)
        self.students.append(student)

    def view_students(self):
        if not self.students:
            print("Students list is empty")
            return

        count = 0
        for item in self.students:
            count += 1
            print(f'{count}, name: {item.name}, age: {item.age}')

    def found_student(self):
        if not self.students:
            print("Students list is empty")
            return

        name = input("Name: ")
        for item in self.students:
            if item.name == name:
                print(item.name, item.age, item.email)

        print("Student not found")

    def edit_student(self):
        if not self.students:
            print("Student list is empty")
            return

        self.view_students()

        try:
            index = int(input("Student ID: "))
        except:
            print("Invalid ID")
            return

        if index < 1 or index > len(self.students):
            print("Invalid ID")
            return

        student = self.students[index - 1]

        student.name = input("New name: ")
        student.phone = input("New phone: ")
        student.age = input("New age: ")
        student.email = input("New email: ")

        print("Student updated successfully!")

class OTM:
    def __init__(self, title):
        self.title = title
        self.groups = []

    def add_group(self):
        title = input("title: ")
        profession = input("profession: ")
        group = Group(title, profession)
        self.groups.append(group)

    def view_groups(self):
        if not self.groups:
            print("Groups list is empty")

        count = 0
        for item in self.groups:
            count += 1
            print(f'{count}. title: {item.title}, profession: {item.profession}')

class ERP:
    def __init__(self):
        self.title = 'ERP'
        self.otms = []

    def add_otm(self):
        title = input("title: ")
        otm = OTM(title)
        self.otms.append(otm)

    def view_otms(self):
        if not self.otms:
            print("OTMs list is empty")

        count = 0
        for item in self.otms:
            count += 1
            print(f'{count}, title: {item.title}')

erp = ERP()

def group_manager(group: Group):
    while True:
        kod = input('1. add student\n2. view student\n3. show one student\n4. edit student\n0.break: ')
        if kod == '1':
            print("=============")
            group.add_student()
            print("-------------")
        elif kod == '2':
            print("=============")
            group.view_students()
            print("-------------")
        elif kod == '3':
            print("=============")
            group.found_student()
            print("-------------")
        elif kod == '4':
            print("=============")
            group.edit_student()
            print("-------------")
        else:
            break

def otm_manager(otm: OTM):
    while True:
        kod = input('1. add group\n2. view groups\n3. group detail\n4. break: ')
        if kod == '1':
            print("==============")
            otm.add_group()
            print("--------------")
        elif kod == '2':
            print("==============")
            otm.view_groups()
            print("--------------")
        elif kod == '3':
            if not otm.groups:
                print("Groups list is empty")
                continue  # FIX

            otm.view_groups()
            index = int(input("group_id: "))

            if index < 1 or index > len(otm.groups):  # FIX
                print("Invalid ID")
                continue

            group = otm.groups[index - 1]
            group_manager(group)
        else:
            break

def erp_manager(ep: ERP):
    while True:
        kod = input("1. add otm\n2. view otms\n3. OTM detail\n4. break: ")
        if kod == '1':
            print("==============")
            ep.add_otm()
            print("--------------")
        elif kod == '2':
            print("==============")
            ep.view_otms()
            print("--------------")
        elif kod == '3':
            if not ep.otms:
                print("OTM is not found")
                continue

            print("==============")
            ep.view_otms()
            print("--------------")

            index = int(input("otm_id: "))

            if index < 1 or index > len(ep.otms):
                print("Invalid ID")
                continue

            otm = ep.otms[index - 1]
            otm_manager(otm)
        else:
            break

erp_manager(erp)