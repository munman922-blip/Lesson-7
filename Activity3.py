print("Enter the marks for 5 subjects")
s1=float(input("Subject 1 :"))
s2=float(input("Subject 2 :"))
s3=float(input("Subject 3 :"))
s4=float(input("Subject 4 :"))
s5=float(input("Subject 5 :"))
total=s1+s2+s3+s4+s5
avg=int(total/5)
if avg in range(70,100):
     print("You passed with pure understanding")
elif avg in range(50,70):
     print("You passed")
elif avg in range(0,50):
     print("You failed")
