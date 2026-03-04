# User se number lena 
num1 = float(input("first number enter karo:"))
num2 = float(input("secon number enter karo:"))

# operation select karna
operation = input("operation choose karo(+, -, *, /,):")

#condition lagana
if operation == "+":
    print("Result:",num1 + num2)
elif operation == "-": 
    print("Result:",num1 - num2)    
elif operation == "*":  
     print("Result:",num1 * num2)   
elif operation == "/": 
   if num2 != 0:
       print("Result:",num1 / num2)   
   else:
    print ("zero se divide nhi kar sakte!")   

else:
    print("Galat operation choose kiya!")
    