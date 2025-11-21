name=input("Enter your firstname here:")
age=int(input("Enter your age here :"))
score=int(input("enter your score here:"))
country=input("what country are u from")
school=input("what school do u go to")
if score<50:
    print(f"""
Hello(name),
you are (age) years old, from (country).
you took this exam from (school) and got a score of ( score)
unfortunately due to your score being very low you have failed this exam so you would have to retake the exam
you can take this exam again if u register again
""")
else:
    print(f"""
hello(name)
you are (age)years old, from (country).
you took this exam from (school) and got a score of (score)
we come with exciting news as we were amazed by your really high score on gthe exam .you will receive your certficicate and scholarship in the next 6 working days,
congratulations we are glad to have you onboard with our establishment
""")
