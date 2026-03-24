def main():
    # Welcome the Operator
    print("Hello there, welcome to Pycalc")
    
    # Get the Operator and the Numbers
    # We use float() so you can calculate ₹420.50 or other decimals!
    opra = input("What do you want to do? (+, -, /, *, %) ")
    x = float(input("First number: "))
    y = float(input("Second number: "))
    
    # Send the data to the comparison engine
    compare(opra, x, y)

def compare(opra, x, y):
    # Fixed: Added quotes around symbols and colons at the end
    if opra == "+":
        print(x + y)
    elif opra == "-":
        print(x - y)
    elif opra == "/":
        # Pro-Tip: Python handles division very well!
        print(x / y)
    elif opra == "*":
        print(x * y)
    elif opra == "%":
        # This finds the Remainder (Modulo)
        print(x % y)
    else:
        print("Invalid Operator")
        
main()