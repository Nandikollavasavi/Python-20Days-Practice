#Mini project 20dys python practies

students=[]

while True:
    print("\n===STUDENT MANAGEMENT SYSTEM===")
    print("\n1.Add Student")
    print("2.View Students")
    print("3.Search Student")
    print("4.Save to file")
    print("5.Read file")
    print("6.Exit")

    try:
        choice=int(input("\nEnter your choice:"))
    except ValueError:
        print("Enter numbers only")
        continue
    
    if choice==1:
        print("\n---Add Student---")
    elif choice==2:
        print("\n---View Students---")
    elif choice==3:
        print("\n---Search Student---")
    elif choice==4:
        print("\n---Save to file---")
    elif choice==5:
        print("\n---Read file---")
    elif choice==6:
        print("---Thank you!---")
        break
    else:
        print("Invalid choice!")
    

    if choice==1:
        student_name=input("Enter Student name:")
        student_age=int(input("Enter Student age:"))
        student_branch=input("Enter Student branch:")

        student=[student_name,student_age,student_branch]
        students.append(student)

        print("Student Added Successfully!")
        
    elif choice==2:
        print(students)
        if len(students)==0:
            print("No students found!")
        else:
            for student in students:
                print("\nName:",student[0])
                print("Age:",student[1])
                print("Branch:",student[2])
    elif choice==3:
        search_name=input("Enter student name to search:")

        found=False

        for student in students:
            if student[0].lower() == search_name.lower():
                print("\nStudent Found!")
                print("Name:",student[0])
                print("Age:",student[1])
                print("Branch:",student[2])
                found=True
                break

            if not found:
                print("Student not found!")
    elif choice==4:
        with open("student_data.txt", "a") as file:
            for student in students:
                file.write(f"Name: {student[0]}\n")
                file.write(f"Age: {student[1]}\n")
                file.write(f"Branch: {student[2]}\n")
                file.write("-------------------\n")

        print("All Students Saved Successfully!")

    elif choice==5:
        file=open("student_data.txt","r")
        print(file.read())
        file.close()
    elif choice==6:
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
        