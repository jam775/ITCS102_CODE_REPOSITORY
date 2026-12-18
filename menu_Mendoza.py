
#ITCS102 FINAL PROJECT
#Python Fundamentals - Interactive Menu Program
#Topic: Print statements, Variables, Operators, Conditionals, Loops, Lists, and Functions. 

def pause():
    input("\nPress ENTER to continue...")


def get_choice(prompt, minimum, maximum):
    "Get a valid whole-number choice from the user"
    while True:
        try:
            choice = int(input(prompt))
            if minimum <= choice <= maximum:
                return choice
            print(f"Please enter a number from {minimum} to {maximum}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def print_menu():
    print("\n" + "=" * 52)
    print("       PYTHON FUNDAMENTALS - INTERACTIVE MENU")
    print("=" * 52)
    print("1. Print Statements")
    print("2. Variables")
    print("3. Operators")
    print("4. Conditionals")
    print("5. Loops")
    print("6. Lists")
    print("7. Functions")
    print("8. About This Program")
    print("0. Exit")
    print("=" * 52)


def print_statements_menu():
    while True:
        print("\n--- PRINT STATEMENTS ---")
        print("1. Display a simple message")
        print("2. Display several lines")
        print("3. Display text and numbers")
        print("0. Back to Main Menu")
        choice = get_choice("Choose an example: ", 0, 3)

        if choice == 1:
            print("\nExample: print(''Hello World!!'')")
            print("Result:")
            print("Hello World!!")
        elif choice == 2:
            print("\nExample:")
            print("print('My name is Janiel.')")
            print("print('I am still learning Python.')")
            print("Result:")
            print("My name is Janiel.")
            print("I am still learning Python.")
        elif choice == 3:
            age = 21
            print("\nExample: print('Age:', 21)")
            print("Result:")
            print("Age:", age)
        else:
            return
        pause()


def variables_menu():
    while True:
        print("\n--- VARIABLES ---")
        print("1. String variable")
        print("2. Integer and float variables")
        print("3. Change a variable's value")
        print("0. Back to Main Menu")
        choice = get_choice("Choose an example: ", 0, 3)

        if choice == 1:
            name = "Ashly"
            print('\nExample: name = "Ashly"')
            print("Result: Name =", name)
        elif choice == 2:
            age = 18
            height = 1.65
            print("\nExample: age = 18; height = 1.65")
            print("Result: Age =", age, "| Height =", height)
        elif choice == 3:
            score = 80
            print("\nStarting value:", score)
            score = 95
            print("After score = 95:", score)
        else:
            return
        pause()


def operators_menu():
    while True:
        print("\n--- OPERATORS ---")
        print("1. Arithmetic operators")
        print("2. Comparison operators")
        print("3. Logical operators")
        print("0. Back to Main Menu")
        choice = get_choice("Choose an example: ", 0, 3)

        if choice == 1:
            a, b = 10, 3
            print("\nValues: a = 10, b = 3")
            print("Addition (+):", a + b)
            print("Subtraction (-):", a - b)
            print("Multiplication (*):", a * b)
            print("Division (/):", a / b)
            print("Modulus (%):", a % b)
        elif choice == 2:
            print("\nExample: 10 > 3")
            print("Result:", 10 > 3)
            print("Example: 10 == 3")
            print("Result:", 10 == 3)
        elif choice == 3:
            age = 18
            has_id = True
            print("\nExample: age >= 18 and has_id")
            print("Result:", age >= 18 and has_id)
        else:
            return
        pause()


def conditionals_menu():
    while True:
        print("\n--- CONDITIONALS ---")
        print("1. If statement")
        print("2. If-else statement")
        print("3. If-elif-else statement")
        print("0. Back to Main Menu")
        choice = get_choice("Choose an example: ", 0, 3)

        if choice == 1:
            number = 8
            print("\nExample: number = 8")
            if number > 0:
                print("The number is positive.")
        elif choice == 2:
            number = 7
            print("\nExample: number = 7")
            if number % 2 == 0:
                print("Result: The number is even.")
            else:
                print("Result: The number is odd.")
        elif choice == 3:
            grade = 90
            print("\nExample: grade = 90")
            if grade >= 90:
                print("Excellent!")
            elif grade >= 75:
                print("Passed.")
            else:
                print("Needs improvement.")
        else:
            return
        pause()


def loops_menu():
    while True:
        print("\n--- LOOPS ---")
        print("1. For loop")
        print("2. While loop")
        print("3. Loop through a range")
        print("0. Back to Main Menu")
        choice = get_choice("Choose an example: ", 0, 3)

        if choice == 1:
            print("\nExample: for item in ['Apple', 'Mango', 'Banana']:")
            for item in ["Apple", "Mango", "Banana"]:
                print(item)
        elif choice == 2:
            print("\nExample: count from 1 to 3 using while")
            count = 1
            while count <= 3:
                print(count)
                count += 1
        elif choice == 3:
            print("\nExample: for number in range(1, 6):")
            for x in range(1, 6,):
                print(x)
        else:
            return
        pause()


def lists_menu():
    while True:
        print("\n--- LISTS ---")
        print("1. Create and display a list")
        print("2. Add an item")
        print("3. Remove an item")
        print("4. Access an item by index")
        print("0. Back to Main Menu")
        choice = get_choice("Choose an example: ", 0, 4)

        fruits = ["Apple", "Mango", "Banana"]
        if choice == 1:
            print("\nList:", fruits)
        elif choice == 2:
            fruits.append("Orange")
            print("\nAfter append('Orange'):", fruits)
        elif choice == 3:
            fruits.remove("Mango")
            print("\nAfter remove('Mango'):", fruits)
        elif choice == 4:
            print("\nList:", fruits)
            print("Item at index 0:", fruits[0])
        else:
            return
        pause()


def functions_menu():
    while True:
        print("\n--- FUNCTIONS ---")
        print("1. Function without a parameter")
        print("2. Function with parameters")
        print("3. Function that returns a value")
        print("0. Back to Main Menu")
        choice = get_choice("Choose an example: ", 0, 3)

        if choice == 1:
            def greet():
                print("Hello! Welcome to My World.")
            print("\nCalling greet():")
            greet()
        elif choice == 2:
            def greet_person(name):
                print("Hello,", name)
            print("\nCalling greet_person('Jam'):")
            greet_person ("jam")
            
        elif choice == 3:
            def add_numbers(a, b):
                return a + b
            answer = add_numbers(5, 3)
            print("\nCalling add_numbers(5, 3)")
            print("Returned answer:", answer)
        else:
            return
       
        pause()



def about_program():
    print("\n--- ABOUT THIS PROGRAM ---")
    print("This program is a simple learning environment for Python beginners.")
    print("It contains examples of:")
    print("- Print statements: displaying information")
    print("- Variables: storing values")
    print("- Operators: calculating and comparing")
    print("- Conditionals: making decisions")
    print("- Loops: repeating instructions")
    print("- Lists: storing multiple items")
    print("- Functions: organizing reusable code")


def main():
    while True:
        print_menu()
        choice = get_choice("Enter your choice: ", 0, 8)

        if choice == 1:
            print_statements_menu()
        elif choice == 2:
            variables_menu()
        elif choice == 3:
            operators_menu()
        elif choice == 4:
            conditionals_menu()
        elif choice == 5:
            loops_menu()
        elif choice == 6:
            lists_menu()
        elif choice == 7:
            functions_menu()
        elif choice == 8:
            about_program()
    
        else:
            print("\nThank you for using Python Fundamentals!")
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()

