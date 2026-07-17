import time

num1 = int(input("first number pls: "))
print("")
oprator = input("yo enter the oprator here: ")
print("")
num2 = int(input("sec number pls : "))
print("")

# Using 'and' ensures both numbers are checked correctly
if num1 >= -1000 and num2 >= -1000:
    print("wait calcolating mb")
    time.sleep(2)
        
# This will now trigger if either number is less than -1000
else:
    print("what are you doing with a negivtive here vro the answer")
    time.sleep(2)

if oprator == "*":
    print(num1 * num2)
elif oprator == "+":
    print(num1 + num2)
elif oprator == "-":
    print(num1 - num2)
elif oprator == "/":
    print(num1 / num2)
else:
    print("wtf are you doing vro try again. no a vaild oprator found")