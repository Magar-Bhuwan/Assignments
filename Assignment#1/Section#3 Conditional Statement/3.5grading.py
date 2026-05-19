# Create a grading system based on marks

sub1 = float(input("Enter a first subject marks = "))
sub2 = float(input("Enter a second subject marks = "))
sub3 = float(input("Enter a third subject marks = "))
sub4 = float(input("Enter a fourth subject marks = "))
sub5 = float(input("Enter a fifth subject marks = "))

total_marks = sub1+sub2+sub3+sub4+sub5
print("Total marks = ", total_marks)
percentage = total_marks/5
print("Percentage = ", percentage)

if(percentage>90):
    print("Grade = A+")
elif(percentage>80):
    print("Grade = A")
elif(percentage>70):
    print("Grade = B+")
elif(percentage>60):
    print("Grade = B")
elif(percentage>50):
    print("Grade = C+")
elif(percentage>40):
    print("Grade = C")
elif(percentage>35):
    print("Grade = D")
elif(percentage<35):
    print("Grade = NG")