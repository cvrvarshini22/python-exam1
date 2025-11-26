students = []   

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")
    students.append(roll + "," + name + "," + marks)
    print("Student Added Successfully")

def view_students():
    if not students:
        print("No Records Found")
    else:
        print("\n--- STUDENT LIST ---")
        for s in students:
            print(s)

def search_student():
    roll = input("Enter Roll No to Search: ")
    found = False
    for s in students:
        if s.startswith(roll):
            print("\nRecord Found:", s)
            found = True
    if not found:
        print("Record Not Found")

def update_marks():
    roll = input("Enter Roll No: ")
    new_marks = input("Enter New Marks: ")
    for i in range(len(students)):
        r, n, m = students[i].split(",")
        if r == roll:
            students[i] = r + "," + n + "," + new_marks
            print("Marks Updated Successfully")
            return
    print("Record Not Found")

def delete_student():
    roll = input("Enter Roll No to Delete: ")
    found = False
    for s in students:
        if s.startswith(roll):
            students.remove(s)
            found = True
            print("Record Deleted Successfully")
            break
    if not found:
        print("Record Not Found")

while True:
    print("\n1 Add  2 View  3 Search  4 Update  5 Delete  6 Exit")
    choice = input("Enter Choice: ")

    if choice == "1": add_student()
    elif choice == "2": view_students()
    elif choice == "3": search_student()
    elif choice == "4": update_marks()
    elif choice == "5": delete_student()
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice")
