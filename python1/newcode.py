
students = {}

def add_student():
    try:
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))

        students[student_id] = {
            "name": name,
            "marks": marks
            
        }

        print("Marks:",marks)

    except ValueError:
        print("Error: Enter valid ID and marks.")
        
    except TypeError:
        print("Error: Invalid data type.")
    

def view_student():
    try:
        student_id = int(input("Enter Student ID: "))
        print(students[student_id]["name"])
        print(students[student_id]["marks"])

    except ValueError:
        print("Enter a valid ID.")

    except KeyError:
        print("Student ID not found.")

def main():
    while True:
        print("\n1. Add Student")
        print("2. View Student")
        print("3. Exit")

        try:
            choice = int(input("Choose option: "))

            if choice == 1:
                add_student()
            elif choice == 2:
                view_student()
            elif choice == 3:
                break
            else:
                print("Invalid choice.")

        except ValueError:
            print("Enter numbers only.")
            raise

main()
