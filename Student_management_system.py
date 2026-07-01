import json
def load_data():
    global students

    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        students = []
    file.close()

def save_data():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)
    file.close()



def add_Student():
    print("To add a student \n")
    name = input("Enter name: ")
    roll_no = int(input("Enter roll no: "))
    age = int(input("Enter age: "))
    branch = input("Enter branch: ")
    cgpa = float(input("Enter CGPA: "))

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student already exist \n")
            return
    student = {"name" : name, "roll_no" : roll_no, "age" : age, "branch" : branch, "cgpa" : cgpa}
    students.append(student)
    save_data()

    print("Student added successfully! \n")

    

def view_Students():
    print("To view  student \n")

    for student in students:
        print(student)
        print("\n")

    
def search_Student():
    print("To search a student \n")
    found = False
    roll_no = int(input("Enter roll no: "))

    for student in students:
        if student["roll_no"] == roll_no:
            print(student)
            found = True
            break
    if not found:
        print("Student not found \n")


def update_Student():
    print("What do you want to update ?")
    print("1. Name \n2. Roll no \n3. Age \n4. Branch \n5. CGPA")
    update = int(input("Enter your choice: "))
    roll_no = int(input("Enter roll no:"))
    found = False
    for student in students:
        if student["roll_no"] == roll_no:
            match update:
                case 1:
                    student["name"] = input("Enter name :")
                case 2:
                    new_roll = int(input("Enter roll no"))
                    duplicate = False

                    for s in students:
                        if s["roll_no"] == new_roll:
                            duplicate = True
                            break
                    if duplicate:
                        print("Roll number already exists.")
                    else:
                        student["roll_no"] = new_roll
                    
                case 3:
                    student["age"] = int(input("Enter age: "))
                case 4:
                    student["branch"] = input("Enter branch: ")
                case 5:
                    student["cgpa"] = float(input("Enter cgpa: "))
                case _:
                    print("Invalid choice")
            save_data()
            print("Student updated successfully!")
            found = True
            break
    if not found:
        print("Student not found \n")
    


def delete_Student():
    print("To delete data of a student \n")
    roll_no = int(input("Enter roll no:"))
    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            print("Student record deleted successfully.")
            save_data()

            return
    print("Student not found.")
            




print("STUDENT MANAGMENT SYSTEM")
students = [] 
load_data()

while True:
    print("1. Add Student \n2. View Students \n3. Search Student \n4. Update Student \n5. Delete Student \n6. Exit")

    choice = int(input("Enter your choice :"))

    

    match choice:
        case 1:
            add_Student()
        case 2:
            view_Students()
        case 3:
            search_Student()
        case 4:
            update_Student()
        case 5:
            delete_Student()
        case 6:
            print("Exiting...")
            break
        case _:
            print("Invalid Choice!")
    
