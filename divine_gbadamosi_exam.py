# Question 1: Basic Calculator

def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Cannot divide by zero"

def calculator():
    print("======CALCULATOR======")

while True:
 number1 = float(input("Enter first number: "))
 number2 = float(input("Enter second number: "))

 print("Select operation:")
 print("1. Add")
 print("2. Subtract")
 print("3. Multiply")
 print("4. Divide")
 print("5. Exit")

 choice = input("Enter choice (1/2/3/4/5/6): ").strip()
 if choice == '5':
       print("\nExisting calculator... Goodbye!")
       break

 try :
    if choice == '1':
     print("Answer:", add(number1, number2))
    elif choice == '2':
     print("Answer:", subtract(number1, number2))
    elif choice == '3':
     print("Answer:", multiply(number1, number2))
    elif choice == '4':
     print("Answer:", divide(number1, number2))
    else:
     print("Invalid choice")
 except ValueError:
            
            print("Error: Please enter valid numbers.")
 except OverflowError:
            
            print("Error: Answer is too large.")





# # Question 2:
# while True:
#     user_input = input("Enter a number (or type 'exit' to quit): ")
#     if user_input == "exit":
#         print("Goodbye!")
#         break
#     else:
#         num = int(user_input)
    
#     if num % 2 == 0:
#         print("The number is even")
#     else:
#         print("The number is odd")



# # Question 3:
# while True:
#     voter = input("Enter your age (or type 'exit' to quit): ")
#     if voter == "exit":
#         print("Goodbye!")
#         break
#     try:
#         age = int(voter) 
#         if age >= 18:
#             print("You can vote")
#         else:
#             print("You cannot vote")
#     except:
#         print("Invalid input")