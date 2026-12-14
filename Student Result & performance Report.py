print("STUDENT RESULT & PERFORMANCE REPORT")

NAME=input("ENTER STUDENT NAME:")
ROLL_NO=float(input("ENTER ROLL NO:"))

M1= float(input("ENTER MARKS IN SUB1:"))
M2= float(input("ENTER MARKS IN SUB2:"))
M3= float(input("ENTER MARKS IN SUB3:"))
M4= float(input("ENTER MARKS IN SUB4:"))
M5= float(input("ENTER MARKS IN SUB5:"))

TOTAL=M1+M2+M3+M4+M5
MAX_MARKS=500

PERCENTAGE=(TOTAL/MAX_MARKS)*100
AVERAGE=TOTAL/5
MARKS_LOST=MAX_MARKS-TOTAL

print(F'''
      NAME:{NAME}
      ROLL_NO:{ROLL_NO}
      ''')
print("--------------------------------------------")

print(F'''
      SUBJECT 1 MARKS:{M1:.2F}
      SUBJECT 2 MARKS:{M2:.2F}
      SUBJECT 3 MARKS:{M3:.2F}
      SUBJECT 4 MARKS:{M4:.2F}
      SUBJECT 5 MARKS:{M5:.2F}
      
      ''')
print("--------------------------------------------")
print(F'''
      TOTAL:{TOTAL}
      MAX_MARKS:{MAX_MARKS}
      AVERAGE:{AVERAGE}
      MARKS_LOST:{MARKS_LOST:.2F}
      ''')
print("-------------------------------------------")
print("Percentage: {:.2f}%".format(PERCENTAGE))
