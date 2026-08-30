students = [
    {
        "name" : "Natalie Jo",
        "program": "CPE",
        "ID": 123,
        "Subject" : ["MATH180", "CPE104", "PHY105"]
    }, 
    {
        "name" : "Xyrielle",
        "program" : "CPE",
        "ID": 1234,
        "Subject" : ["MATH180", "CPE104", "PHY105"]
    },
        {
        "name" : "Alyssa",
        "program" : "CPE",
        "ID": 123,
        "Subject" : ["MATH180", "CPE104", "PHY105"]
    }
                                                        #list already made yall
]

def addStudents():                                              # this for new student enrolling
    student = {}
    student["name"] = input("Please Enter Your Name: ")
    student["program"] = input("Please Enter Your Program: ")

    while True:
        student_id = input("Please Enter Your Student ID Number: ")

        # Check if id exists
        if any(str(s["ID"]) == student_id for s in students):
            print("That Student ID already exists. Please enter a different ID.")
        else: 
            student["ID"] = student_id
            break

    Subject = []
    while True:
        enroll = input("Input the subject you would like to enroll: ")          #brah ts needs unique ID identifier pls add that
        Subject.append(enroll)
        again = input("Would you like to add another? (yes/no): ")              # shud add edit feat gng
        if again.lower() != "yes":                                              # yknow incase bruv changes mind
            break

    student["subjects"] = Subject               
    students.append(student)

def viewStudents():
    print("Here are the enrolled students")
    for student in students:
        print(f"{student["name"]} ID: {student["ID"]}")


def editSubjects():
    print("Choose your User")
    for x in students:
            print(f"{students["name"]} [{x}]")

            choose = input("Enter Student Index; ")        # yall this shud append and remove  student via index and go to view their and subject and give option to change em
                                                            # its lowk 12:34AM imma spam sum func for yall
editSubjects()
# can yall make his edit subj have their ID as password eme ko lang bakit aangal kayo >:<

# last touches nalang ang menu bar pls dm me for progress

