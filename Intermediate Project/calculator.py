history =  []

while True:
    op = input("Choose the operation (+ - * / , h= history , q =quit):")
    if op == ("q"):
        print("Goodbye!")
        break
    elif op == ("h"):
        print("History:",history)
        continue
    #ask numbers
    a= float(input("Enter a first number: "))
    b= float(input("Enter a second number: "))
    # operator = ["+ - / *"] my logic error
    if op == "+":
        result= a+b
    elif op == "-":
        result = a-b
        
    elif op == "*":
        result = a*b
        
    elif op == "/":
        result = a/b
    else:
        print("Invalid operator")
        continue
    
    # l= int[a,b] 
    # add = a+b 
    # sub = a-b 
    # div =a/b 
    # mul = a*b
    # print("Enter your 1st number: ")
    
    # input1 = ("Chooses Operator")
    # print("Enter your second number ")
    # output = ()
    # print("Enter your next number or (q to quit )")
    # output()
    # print()
    print("Result:",result)
    history.append(result)