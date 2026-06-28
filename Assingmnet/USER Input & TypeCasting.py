#Take the name from the user and greet him in this form - Hello, username
'''
x = input(' Enter Your Name ')
#result = 'Hello, ',x
print('Hello', x)
'''
#2 Take input of the length and breadth of a rectangle from the user and print the area of it.
'''

length = int(input('Enter the length '))
Breadth = int(input('Enter the Breadth '))
formula = length * Breadth
print('Area of Rectangle', formula)
'''

#3 Body mass index (BMI) is a measure of body fat based on height and weight that applies to adult men and women. The Table below shows how healthy you are with respect to your BMI.
'''
Weight = float(input('Please Enter your Weight'))
print(Weight, type(Weight))
Height = float(input('Please Enter your Height'))

Height_m = Height / 100
BMI = round(Weight / (Height_m ** 2), 1)

print(BMI)
if BMI < 18.5:
    print("Weight Status: Underweight")
elif 18.5 <= BMI <= 24.9:
    print("Weight Status: Normal range")
elif 25.0 <= BMI <= 29.9:
    print("Weight Status: Overweight")
else:
    print("Weight Status: Obese")

'''
#Q4 Take Principle, Rate, and Time From User and Calculate Simple Interest. Formula For Simple Interest is:
''' 
princ = int(input(' Enter the Principle Amount '))
rate = float(input(' Enter the intrest rate '))
time = int(input('Enter the Time'))
print([princ,rate,time])
SI = (princ * rate * time)/100

print(SI)
'''

'''
#Q5 Your task is to take name and age  and  location from user and print the following message  : Hello Everyone , I am xyz and i am xyz years old and i live in xyz.
name = input('Enter yourr Name')
age = int(input('Enter your age '))
location = input('Enter your location ')
print(f'Hello Everyone , I am {name} and I am {age} years old and I have live in {location}')
'''
'''
#Q6 Suppose there are many N numbers of people in the Army. We need to distribute them in G groups. Take the number of people from users and the Number of Groups and tell how many are left without Group.
num = int(input('Enter the number of ppl: '))
group = int(input('Enter the number of group'))

check_no_group = num % group
print(check_no_group)

print(f'Rest of ppl who are not in group :{check_no_group} ')
'''



""" #Q7: Take Temperature in Fahrenheit and convert it into Celsius. Formula:  C = 5/9 * ( F - 32 )

Temp = float(input('Enter the Temp: '))
Far = (Temp - 32) * 5/9 
print(f'Entered Temp is converted from Cel to Fahrenheit: {Far}') """

""" # Take two variables from user value and power and print the solution value raised to power. Such as value = 3 and power = 2 then solution is 9
value = float(input('Enter the value '))
power = float(input('Ebetr the Power '))
sol = value ** power
print(f'Solution Value raise to power is {sol}') """

#9 Tom had y amount in his bank and jeff withdrew x amount where x is always less than y. Print the remaining balance in Tom's account. Take x and y from the user.

""" tom = int(input('Enter the amount you have '))
jeff = int(input('Enter the amount to withdrew'))
TomBal = tom - jeff
print(f'balace of Tom acc, {TomBal}') """

#Q10 Take the base and height of a triangle from the user and calculate the area of the triangle.area=(base * height)*1/2

""" base = float(input('Enter the base of the triangle '))
height = float(input('Enter the height of the triangle'))
area = (base * height)*1/2
print(f'area of the triangle {area}') """
