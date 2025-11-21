student_record = dict()
student = dict()
student['name'] = input("Enter student's name:")  
student['age'] = int(input("Enter student's age:"))  
student['class'] = input("Enter student's class:")  
student['gender'] = input("Enter student's gender:")
student['school_fee'] = float(input("Enter student's school fee:")) 
student_record['student1'] = student
print(student_record) 
if 'student1' in student_record:
    print("Student record added successfully.") 
    for student1, details in student_record.items():
        print(f"Details of {student1}:")
        for key, value in details.items():
            print(f"{key}: {value}")