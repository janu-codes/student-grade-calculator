print("Welcome to the grade calculator")
count = int(input("Enter the number of students: "))    
for i in range(count):
    name = input("Enter the name of student: ")
    print("\nchoose your stream")
    print("1. Science")
    print("2. Commerce")
    print("3. Humanities")
    print("4. exit")
    choice = input("Enter your choice :")
    if choice == "1":
        print("You have chosen Science stream")
        subjects = ["Physics", "Chemistry", "Mathematics", "Biology", "English"]
    elif choice == "2":
        print("You have chosen Commerce stream")
        subjects = ["Accountancy", "Business Studies", "Economics", "Mathematics", "English"]
    elif choice == "3":
        print("You have chosen Humanities stream")
        subjects = ["History", "Political Science", "Sociology", "Psychology", "English"]
    elif choice == "4":
        print("Exiting the program")
        exit()   
    else:
        print("Invalid choice. Please restart the program and choose a valid option.")
        exit()
        total=0
        for subject in subjects:
            mark = float(input("enter " + subject + "mark: "))             
            total += mark
            percentage = (total/500)*100
            if percentage >= 90:
                grade = "A+"
            elif percentage >= 80:
                grade = "A"
            elif percentage >= 70:
                grade = "B"
            elif percentage >= 60:
                grade = "C"
            elif percentage >= 50:
                grade = "D"
            else:
                grade = "F"
        print("\n====RESULT====")
        print("name",name)
        print("total marks:", total)
        print("percentage:", percentage)
        print("grade :",grade)
