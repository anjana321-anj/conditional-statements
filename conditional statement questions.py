# Question-1
number = int(input("Enter the number"))
if number > 0:
 print("The number is positive")
elif number < 0:
    print("The number is negative")
else:
    print("The number is zero")


# Question-2
number = int(input("Enter the number"))
if number > 1 and number <= 100: #number>1<100:
    print("Yes, the number is between 1 and 100")
else:
    print("No, the number is not between 1 and 100")
    

# Question-3
num = int(input("Enter the number: "))
if num%2 == 0:
    print("even")
else:
    print("odd")


# Question-4
marks = int(input("Enter the marks"))
if marks < 40:
    print("E")
elif marks>40 and marks<=49:
    print("D")
elif marks>50 and marks<=59:
    print("C")
elif marks>60 and marks<=69:
    print("B")
elif marks>70 and marks<=79:
    print("B+")
elif marks>80 and marks<=89:
    print("A")
elif marks>90 and marks<=100:
    print("A+")


# Question-5
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
operator = input("Enter the operator:(+,-,*,/)")
if operator=="+":
    print(f"result:{num1+num2}")
elif operator=="-":
    print(f"result:{num1-num2}")
elif operator=="*":
    print(f"result:{num1*num2}")
elif operator=="/":
    print(f"result:{num1/num2}")
else:
    print(f"result:Invalid")
    
    
# Question-6
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible for voting")
else:
    print("Not eligible for voting")
    
    
# Question-7
username = input("Enter username: ")
password = input("Enter password: ")
if username == "admin":
    if password == "1234":
        print("Login successful")
    else:
        print("Incorrect password")
else:
    print("Incorrect username")
    
    
# Question-8
num = int(input("Enter a number: "))
if num % 7 == 0:
    print("Number is divisible by 7")
else:
    print("Number is not divisible by 7")


#  Question=1
a = int(input("Enter the number : "))
b = int(input("Enter the number : "))
c = int(input("Enter the number : "))
if a==b and b==c and c==a:
    print("All numbers are equal")
elif a==b or c==a or b==c:
    print("Two numbers are equal")
else:
    print("All numbers are different")


# Question=2
num = int(input(" Enter the number : "))
if num%7==0:
    print("Divisible by 7")
else:
    print("Not Divisible")


# Qn=Problem
floor = int(input("Enter the floor number : "))
if floor<5:
    print("Lift should go down")
elif floor>5:
    print("Lift should go up")
else:
    print("Stay at current floor")


# Question=3
num = int(input("Enter the number : "))
if num > 0:
    print("The number is positive")
    if num%2 == 0:
         print("Even")
    else:
     print("Odd")  
elif num < 0:
    print("The num is negative")
else:
    print("The number is zero")
    

# Question-4
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print("Greater number is:", a)
elif b > a:
    print("Greater number is:", b)
else:
    print("Both numbers are equal")
    if a > 0:
        print("The number is Positive")
    elif a < 0:
        print("The number is Negative")
    else:
        print("The number is Zero")


# Question=5
num=int(input(" Enter the number : "))
if num%3==0 and num%5==0:
    print("Fizz Buzz")
elif num%3==0 and num%5!=0:
    print("Fizz")
elif num%3!=0 and num%5==0:
    print("Buzz")
else:
    print("Usual")
    
    
# Question=6
import random
result = random.randint(0,5)
if result==0:
    print("Flamingos turn pink from eating shrimp")
elif result==1:
    print("The only food that doesn't spoil is honey")
elif result==2:
    print("Shrimp can only swim")
elif result==3:
    print("A taste bud's life span is about 10 days")
elif result==4:
    print("It is impossible to sneeze while sleeping")
else:
    print("It is illegal to sing off-key in North Carolina")

# Question=6
import random
result=random.randint(0,5)
dict={0:"Flamingos turn pink from eating shrimp",1:"The only food that doesn't spoil is honey",2:"Shrimp can only swim",3:"A taste bud's life span is about 10 days",4:"It is impossible to sneeze while sleeping",5:"It is illegal to sing off-key in North Carolina"}
print(dict[result])


# Question=7
amount=int(input("Enter the amount"))
customer=input("is_member(True/False):")
if amount>1000 and customer==True:
    Final_amount=amount-0.2*amount
    print(f"total amount={Final_amount}")
elif amount>1000 and customer!=True:
    Final_amount=amount-0.1*amount
    print(f"total amount={Final_amount}")  
else:
    print(f"total amount={amount}")  


# Question-8
Earth_weight=float(input(" Enter the weight : "))
Planet_number=int(input(" Enter the number : "))
if Planet_number==1:
    print("Planet:Mercury")
    result=Earth_weight*0.38
    print(f"destination weight={result}")
elif Planet_number==2:
    print("Planet:Venus")
    result=Earth_weight*0.91
    print(f"destination weight={result}")
elif Planet_number==3:
    print("Planet:Mars")
    result=Earth_weight*0.38
    print(f"destination weight={result}")
elif Planet_number==4:
    print("Planet:Jupiter")
    result=Earth_weight*2.53
    print(f"destination weight={result}")
elif Planet_number==5:
    print("Planet:Saturn")
    result=Earth_weight*1.07
    print(f"destination weight={result}")
elif Planet_number==6:
    print("Planet:Uranus")
    result=Earth_weight*0.89
    print(f"destination weight={result}")
elif Planet_number==7:
    print("Planet:Neptune")
    result=Earth_weight*1.14
    print(f"destination weight={result}")
else:
    print("Invalid Planet")
    
# question-9
m1 = float(input("Enter marks of subject 1: "))
m2 = float(input("Enter marks of subject 2: "))
m3 = float(input("Enter marks of subject 3: "))
m4 = float(input("Enter marks of subject 4: "))
total = m1 + m2 + m3 + m4
percentage = total / 4
print("Total Marks:", total)
print("Percentage:", percentage)
if percentage > 70:
    print("Grade: Distinction")
elif percentage > 60:
    print("Grade: First")
elif percentage > 40:
    print("Grade: Pass")
else:
    print("Grade: Fail")
    

# Question-10
cost = float(input("Enter cost price of the bike: "))
if cost > 100000:
    tax = cost * 0.15
elif cost > 50000:
    tax = cost * 0.10
else:
    tax = cost * 0.05
print("Road Tax to be paid: Rs", tax)


# Question-11
salary = float(input("Enter salary: "))
years = int(input("Enter years of service: "))
if years > 10:
    bonus = salary * 0.10
elif years >= 6:
    bonus = salary * 0.08
else:
    bonus = salary * 0.05
print("Bonus Amount: Rs", bonus)

    
# Question-12
age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ")
days = int(input("Enter number of days: "))
if age >= 18 and age < 30:
    if gender == 'M':
        wage = 700
    elif gender == 'F':
        wage = 750
    else:
        wage = 0
elif age >= 30 and age <= 40:
    if gender == 'M':
        wage = 800
    elif gender == 'F':
        wage = 850
    else:
        wage = 0
else:
    wage = 0
total_wages = wage * days
print("Total Wages: Rs", total_wages)

    
# Question-13
is_valid = True
balance = 5000
correct_pin = 123
if is_valid:
    pin = int(input("Enter PIN: "))

    if pin == correct_pin:
        print("1. Withdraw")
        print("2. Check Balance")
        print("3. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            amount = int(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance = balance - amount
                print("Withdrawal successful")
                print("Remaining Balance: Rs", balance)
            else:
                print("Insufficient balance")

        else:
            if choice == 2:
                print("Current Balance: Rs", balance)
            else:
                if choice == 3:
                    print("Thank you for visiting")
                else:
                    print("Invalid option")
    else:
        print("Wrong PIN")
else:
    print("Invalid card")
   
    
# Question-14
print("Welcome to the Magic Forest")
direction = input("Go north or south? ")
if direction == "south":
    print("Game Over")
else:
    if direction == "north":
        action = input("Cross the river or follow the path? ")

        if action == "cross the river":
            print("Game Over")
        else:
            if action == "follow the path":
                choice = input("Choose fairy, ogre, or elf: ")

                if choice == "elf":
                    print("You Win")
                else:
                    print("Game Over")


# Question-1
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if a >= b and a >= c:
    print("Largest number:", a)
elif b >= a and b >= c:
    print("Largest number:", b)
else:
    print("Largest number:", c)


# Question-2
m = int(input("Enter month number: "))
if m == 1:
    print("January")
elif m == 2:
    print("February")
elif m == 3:
    print("March")
elif m == 4:
    print("April")
elif m == 5:
    print("May")
elif m == 6:
    print("June")
elif m == 7:
    print("July")
elif m == 8:
    print("August")
elif m == 9:
    print("September")
elif m == 10:
    print("October")
elif m == 11:
    print("November")
elif m == 12:
    print("December")
else:
    print("Invalid month")


# Question no-3:
a=int(input("Enter first num : "))
b=int(input("Enter second num : "))
print("Before swapping:",a,b)
a,b=b,a
print("After swapping:",a,b)


# question no-4:
age=int(input("Enter the age : "))
membership=input("is_member(True/False):")
if age<12:
    print("Ticket price : free")
else:
  if age>12 and age<60:
      if membership=="True":
          print("Ticket price : 150")
      else:
          print("Ticket price : 200")
  else:
     print("Ticket price : 100")
          
          
# Question no-5:
units=int(input(" Enter the unit : "))
cost=0
if units<100:
    cost=units*5
    print(f"Electric bill is : {cost}")
elif units>100 and units<300:
    cost=100*5+((units-100)*8)
    print(f"Electric bill is : {cost}")
else:
    cost=100*5+200*8+((units-300)*10)
    print(f"Electric bill is : {cost}")
    
    
# Question no-6:
p1=input("Enter the move(rock/paper/scissor):")
p2=input("Enter the move(rock/paper/scissor):")
if p1=="rock":
    if p2=="rock":
        print("Its a tie")
    else:
        if p2=="paper":
            print("p2 wins")
        else:
            print("p1 wins")
elif p1=="paper":
    if p2=="rock":
        print("p1 wins")
    else:
        if p2=="paper":
            print("Its a tie")
        else:
            print("p2 wins")
else:
    if p2=="scissors":
        print("Its a tie")
    else:
        if p2=="paper":
            print("p1 wins")
        else:
            print("p2 wins")    
            
            
# Question no-7:
a = int(input("Enter students in class A: "))
b = int(input("Enter students in class B: "))
c = int(input("Enter students in class C: "))
desks_a = (a + 1) // 2
desks_b = (b + 1) // 2
desks_c = (c + 1) // 2
total_desks = desks_a + desks_b + desks_c
print("Minimum desks required:", total_desks)



