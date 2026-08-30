students = [
    {
        "name" : "Natalie Jo",
        "program": "CPE",
        "ID": 123,
        "subjects" : ["MATH180", "CPE104", "PHY105"]
    }, 
    {
        "name" : "Xyrielle",
        "program" : "CPE",
        "ID": 1234,
        "subjects" : ["MATH180", "CPE104", "PHY105"]
    },
        {
        "name" : "Alyssa",
        "program" : "CPE",
        "ID": 123,
        "subjects" : ["MATH180", "CPE104", "PHY105"]
    }
                                                        #list already made yall
]

def addStudents():                                              # this for new student enrolling
    student = {}

    student["name"] = input("Please Enter Your Name: ")
    student["program"] = input("Please Enter Your Program: ")

    # unique student id
    while True:
        student_id = input("Please Enter Your Student ID Number: ")

        # check if student id exists
        if any(str(s["ID"]) == student_id for s in students):
            print("That Student ID already exists. Please enter a different ID.")
        else:
            student["ID"] = student_id
            break

    # add subject
    Subjects = []

    while True:
        enroll = input("Input the subject you would like to enroll: ")          #brah ts needs unique ID identifier pls add that
        Subjects.append(enroll)

        again = input("Would you like to add another? (yes/no): ") # shud add edit feat gng
        
        if again.lower() != "yes":                                              # yknow incase bruv changes mind
            break

    student["subjects"] = Subjects               
    students.append(student)
    print("\nStudent successfully added!")

def viewStudents():
    print("\nHere are the enrolled students")

    for student in students:
        print(f"{student['name']} | ID: {student['ID']} | " f"Program: {student['program']}")

def editSubjects():
    print("Choose your User")

    # display student with their index
    for x in range(len(students)):
        print(f"[{x}] {students[x]['name']}")
    choose = int(input("\nEnter Student Index: "))

    # get selected student
    student = students[choose]

    # use student id as password @nat check this bruv
    password = input("Enter your Student ID: ")
    if password != str(student["ID"]):
        print("Incorrect Student ID!")
        return

    print(f"\nWelcome, {student['name']}!")
    print("Your subjects:")
    for subject in student["subjects"]:
        print(f"- {subject}")

    while True:
        print("\n===== EDIT SUBJECTS =====")
        print("[1] Add Subject")
        print("[2] Remove Subject")
        print("[3] View Subjects")
        print("[4] Exit")
        option = input("Choose an option: ")

        # add subject
        if option == "1":
            new_subject = input("Enter subject to add: ")

            if new_subject in student["subjects"]:
                print("You are already enrolled in this subject!")
            else:
                student["subjects"].append(new_subject)
                print(f"{new_subject} added successfully!")

        # remove subject
        elif option == "2":
            if len(student["subjects"]) == 0:
                print("You have no subjects enrolled.")
                continue

            print("\nYour subjects:")

            for x in range(len(student["subjects"])):
                print(f"[{x}] {student['subjects'][x]}")
            
            remove = int(input("Enter Subject Index to remove: "))

            if remove >= 0 and remove < len(student["subjects"]):
                removed = student["subjects"].pop(remove)
                print(f"{removed} removed successfully!")
            else:
                print("Invalid subject index!")

        # view subjects
        elif option == "3":
            print("\n===== YOUR SUBJECTS =====")
           
            for subject in student["subjects"]:
                print(f"- {subject}") 

        # EXIT
        elif option == "4":
            print("Returning to main menu...")
            break
        else:
            print("Invalid option!")

editSubjects()
# can yall make this edit subj have their ID as password eme ko lang bakit aangal kayo >:<
# nilagay ko un password sa def_editSubjects -aly

# last touches nalang ang menu bar pls dm me for progress
