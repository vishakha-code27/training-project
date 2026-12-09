
import sys

class CRUD:
    def __init__(self):
        print("Student Management System")
        self.studentID = []
        self.studentName = []
        self.studentRollNo = []
        self.studentCity = []

    def addStudent(self):
        self.studentID.append(input("Enter student ID:"))
        self.studentRollNo.append(input("Enter student RollNo:"))
        self.studentName.append(input("Enter student Name:"))
        self.studentCity.append(input("Enter student City:"))

    def showStudent(self):
        print("Student details are: \n")
        print("StudentID\tStudentRollNo\tStudentName\tStudentCity")

        for c in range(60):
            print("-", end="")
        print()

        for i in range(len(self.studentID)):
            print(self.studentID[i], "\t\t", self.studentRollNo[i],
                  "\t\t", self.studentName[i], "\t\t", self.studentCity[i])

    def start(self):
        while True:
            print("\n1. Add Student")
            print("2. Show Student")
            print("3. Update Student")
            print("4. Delete Student")
            print("5. Exit")

            ch = int(input("Select any choice: "))

            if ch == 1:
                self.addStudent()
            elif ch == 2:
                self.showStudent()
            elif ch == 3:
                self.updateStudent()
            elif ch == 4:
                self.deleteStudent()
            elif ch == 5:
                print("Thank You!")
                sys.exit()
            else:
                print("Invalid choice..!\n")

    def updateStudent(self):
        newstudentID = input("Enter student ID:")

        for i in range(len(self.studentID)):
            if newstudentID == self.studentID[i]:
                print("Matched Student Data Are:")
                print("1 Student Roll No:", self.studentRollNo[i],
                      "\n2 Student Name:", self.studentName[i],
                      "\n3 Student City:", self.studentCity[i],
                      "\n4 Don't Want to Update")

                ch = int(input("Select Above Option To Update:"))

                if ch == 1:
                    self.studentRollNo[i] = input("Enter student Roll No:")
                elif ch == 2:
                    self.studentName[i] = input("Enter student Name:")
                elif ch == 3:
                    self.studentCity[i] = input("Enter student City:")
                elif ch == 4:
                    return
                else:
                    print("Invalid choice!")
                    return

                print("Data updated...")
                return

        print("Student ID not found!")

    def deleteStudent(self):
        newstudentID = input("Enter student ID:")

        for k in range(len(self.studentID)):
            if newstudentID == self.studentID[k]:
                print("Matched Student Data Are:")
                print("1 StudentRollNo:", self.studentRollNo[k],
                      "\n2 StudentID:", self.studentID[k],
                      "\n3 StudentName:", self.studentName[k],
                      "\n4 StudentCity:", self.studentCity[k])

                ch = input("Do you really want to delete this record (y/n):")

                if ch == "y" or ch == "Y":
                    del self.studentID[k]
                    del self.studentRollNo[k]
                    del self.studentCity[k]
                    del self.studentName[k]
                    print("Record deleted...")
                else:
                    print("Record not deleted.")

                return

        print("Student ID not found!")


if __name__ == '__main__':
    obj = CRUD()
    obj.start()
