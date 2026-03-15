HISTORY_FILE = "history.txt" # Define the file name for storing calculation history

def show_history():
    file = open(HISTORY_FILE, 'r') # Open the history file in read mode
    lines = file.readlines()
    if len(lines) == 0:
        print("No history found!") # If the history file is empty, print a message
    else:
        for line in reversed(lines):
            print(line.strip())
        file.close()
def clear_history():
    file = open(HISTORY_FILE, 'w') # Open the history file in write mode to clear its contents
    file.close()
    print("History cleares.") # Print a message indicating that the history has been cleared

def save_to_history(equation, result):
    file= open(HISTORY_FILE, "a")
    file.write(equation + "=" + str(result) + "\n") # Write the equation and result to the history file
    file.close()

def calculate(user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print("Invalid input. Use format: number operator number ( e.g 8 + 5 )") # Check if the input is in the correct format
        return
    
    num1 = float(parts[0])
    op = parts[1]
    num2= float(parts[2])
    
    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = num1 / num2
    else:
        print("Invalid operator. USE ONLY + - * /.")
        return
    if int(result) == result:
        result = int(result) # Convert the result to an integer if it is a whole number
        print(f"Result: {result}")
        save_to_history(user_input, result) 
    
    def main():
        print("----SIMPLE CALCULATOR WITH HISTORY----")
        while True:
            user_input = input("Enter calculation (+, -, *, /) or command (history , clear):")
            if user_input == "exit":
                print("GOODBYE")
                break
            elif user_input == "history":
                show_history()
            elif user_input == "clear":
                clear_history()
            else:
                calculate(user_input)
    main()             