#Take Input for the student that he can attend the exam or not
medical_cause = input("Did you have a medical cause? (Y/N): ").strip().upper()

#Checking the user input and predicting output accordingly
if medical_cause == 'Y': #Condition
    print("You are allowed")
else:
    #Take input of the Attendance
    atten = int(input("Enter the attendance of the students: "))

    if atten>= 75:
        print("Allowed")
    else:
        print("Not allowed")    