height = float (input("enter your height in centimeters:"))
weight = float (input("enter your weigth in centimeters:"))
BMI = weight / (height / 100) **2
print("your BMI is :\n",BMI)
if BMI <= 18.4 :
    print("you are underweight\n")
elif BMI <= 24.9 :
    print("you are healthy\n")
elif BMI <= 29.9 :
    print("you are over weight\n")
elif BMI <= 34.9 :
    print("you are severely over weight")
elif BMI <= 39.9 :
    print("you are obese\n")
else :
    print("you are severely obese\n")
