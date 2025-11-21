print(f""
hello{name}
you are {age}
A = 100-90
B = 90-80
C = 80-70
D = 70-60
E = 60-50
F = 50-0


score = int(input("enter your score here:"))
if score <=100 and score>=90:
   print("grade:A")
elif score < 90 and score >=80:
   print("grade: B")
elif score < 80 and score>=70:
    print("Grade: C")
elif score <70 and score >=60:
    print("grade: D")
elif score <60 and score>=50:
    print("Grade:E")
elif score <50 and score >=0:
    print ("Grade:F")
else:
    print("invalid score,Try again")
