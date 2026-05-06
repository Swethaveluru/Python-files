english = float(input("please enter English Marks: "))
math = float(input("please enter Math score: "))
computers = float(input("please enter Computer Marks: "))
physics = float(input("please enter Physics Marks: "))
chemistry = float(input("please enter Chemistry Marks: "))
if english>100 or math>100 or computers>100 or physics>100 or chemistry>100:
    print("one of the marks is greater than 100....please check and enter valid value")
else:
     total = english+math+computers+physics+chemistry
     percentage = (total/500) * 100
     print("Total Marks = %.2f" %total)
     print("Marks percentage = %.2f" %percentage)
     if(percentage >= 90):
        print("A Grade")
     elif(percentage >= 80):
        print("B Grade")
     elif(percentage >= 70):
        print("C Grade")
     elif(percentage >= 60):
        print("D Grade")
     elif(percentage >= 40):
        print("E Grade")
     else:
        print("fail")
