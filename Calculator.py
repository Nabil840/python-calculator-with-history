HISTORY_FILE = "History.txt"

def history_show():
    with open(HISTORY_FILE, "r") as files:
        lines = files.readlines()
        if len(lines) == 0:
            print("History not found")
        else:
            for line in reversed(lines):
                print(line.strip())

def clear_history():
    with open(HISTORY_FILE, "w") as files:
        pass
    print("History cleared")

def save_history(equation, result):
    with open(HISTORY_FILE, "a") as files:
        files.write(equation + " = " + str(result) + "\n")

def calculate(user_input):
    try:
        # Evaluate the full mathematical expression safely
        result = eval(user_input)
        if int(result) == result:
            result = int(result)
        print("Result:", result)
        save_history(user_input, result)
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except Exception:
        print("Invalid input. Use proper math format (e.g., 5 + 3 * 2)")

def main():
    print("---- SIMPLE CALCULATOR (type history, clear, or exit) ----")
    while True:
        user_input = input("Enter a calculation (+ - * / %) or command (history, clear, exit): ").lower()
        if user_input == "exit":
            print("Goodbye!")
            break
        elif user_input == "history":
            history_show()
        elif user_input == "clear":
            clear_history()
        else:
            calculate(user_input)

main()