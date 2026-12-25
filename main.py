import math
import random
from uuid import uuid4
from datetime_ops import timemodule
from File_ops import Filemodule

class MathModule:

    def factorial():
        input_number = int(input("Enter a number to calculate factorial: "))
        factorial_result = math.factorial(input_number)
        print(factorial_result)

    # 2. Solve Compound Interest
    def compound_interest():
        principal = float(input("Enter Principal amount: "))
        rate_or_radius = float(input("Enter Rate of Interest (%): "))
        time_years = float(input("Enter Time (years): "))
        times_per_year = int(input("Enter number of times interest compounded per year: "))

        # Compound Interest formula: A = P * (1 + r/n)^(n*t)
        total_amount = principal * (1 + (rate_or_radius/100)/times_per_year) ** (times_per_year*time_years)
        interest_earned = total_amount - principal

        print(f"Compound Interest = {interest_earned:.2f}")
        print(f"Total Amount = {total_amount:.2f}")

    # 3. Trigonometric Calculations
    def trigonometry():
        print("\nTrigonometric Operations:")
        print("1. sin(x)")
        print("2. cos(x)")
        print("3. tan(x)")
        user_option = int(input("Enter your choice: "))

        angle_degrees = float(input("Enter angle in degrees: "))
        angle_radians = math.radians(angle_degrees)  # convert degrees → radians

        if user_option == 1:
            print(f"sin({angle_degrees}) = {math.sin(angle_radians):.4f}")
        elif user_option == 2:
            print(f"cos({angle_degrees}) = {math.cos(angle_radians):.4f}")
        elif user_option == 3:
            print(f"tan({angle_degrees}) = {math.tan(angle_radians):.4f}")
        else:
            print("Invalid choice!")

    # 4. Area of Geometric Shapes
    def area_shapes():
        print("\nChoose Shape:")
        print("1. Circle")
        print("2. Rectangle")
        print("3. Triangle")
        print("4. Square")
        user_option = int(input("Enter your choice: "))

        if user_option == 1:
            rate_or_radius = float(input("Enter radius: "))
            print(f"Area of Circle = {math.pi * rate_or_radius * rate_or_radius:.2f}")
        elif user_option == 2:
            rect_length = float(input("Enter length: "))
            base_or_breadth = float(input("Enter breadth: "))
            print(f"Area of Rectangle = {rect_length * base_or_breadth:.2f}")
        elif user_option == 3:
            base_or_breadth = float(input("Enter base: "))
            tri_height = float(input("Enter height: "))
            print(f"Area of Triangle = {0.5 * base_or_breadth * tri_height:.2f}")
        elif user_option == 4:
            square_side = float(input("Enter side: "))
            print(f"Area of Square = {square_side * square_side:.2f}")
        else:
            print("Invalid choice!")


class randommodule:
    def randomNumber():
        range_start = int(input("Enter the start range : "))
        range_end = int(input("Enter the end range : "))
        print("Random Numbers : ", random.randint(range_start, range_end))

    def randomList():
        list_size = int(input("Enter the size of list : "))
        range_start = int(input("Enter the start range : "))
        range_end = int(input("Enter the end range : "))

        random_values = []
        for index in range(list_size):
            input_number = random.randint(range_start, range_end)
            random_values.append(input_number)

        print("random List : ", random_values)

    def randomPassword():
        password_length = int(input("Enter the length of password : "))
        if password_length <= 0:
            print("Password Length Must be Greater than 0.")
            return
            
        lowercase_chars = 'abcdefghijklmnopqrstuvwxyz'
        uppercase_chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        number_chars = '0123456789'
        special_chars = '!@#$%^&*()-_=+[{]}|;:,.<>?/~`'
        all_chars = lowercase_chars + uppercase_chars + number_chars + special_chars

        new_password = ""
        for index in range(password_length):
            new_password += random.choice(all_chars)

        print("Random Password :", new_password)

    def randomOtp():
        otp_code = ""
        for index in range(8):
            otp_code += str(random.randint(0,9))
        print("Random Otp : ", otp_code)

class Unique_identifier:
        
    def unique_ID():
        print("\nGenerate Unique Identifier (UUID):")
        new_uuid = uuid4()
        print(f"Generated UUID: {new_uuid}\n")
     
class ExplorreModule:
    def dir_func():
        print("\n========================")
        print("Explore Module Attributes:")
        library_name = input("Enter module name to explore: ")

        loaded_library = __import__(library_name)

        member_list = dir(loaded_library)

        print(f"\nAvailable Attributes in {library_name} module:")
        print(member_list)

        print("========================\n")


   

print("==================================")
print("Welcome to Multi-Utility Toolkit")
print("==================================")
print("Choose an option:")

while True:

    print("\n1. Datetime and Time Operations")
    print("2. Mathematical Operations")
    print("3. Random Data Generation")
    print("4. Generate Unique Identifiers")
    print("5. File Operations")
    print("6. Explore Module Attributes")
    print("7. Exit")
    print("==================================")

    user_option = int(input("Enter your choice: "))

    if user_option == 1:
        while True:
            print("\n1. Display current date and time ")
            print("2. Calculate difference between two dates/times")
            print("3. Format date into custom format")
            print("4. Stopwatch")
            print("5. Countdown Timer")
            print("6. Back to Main Menu")

            user_option = int(input("\nEnter your choice: "))

            if user_option == 1:
                timemodule.currenttime()

            elif user_option == 2:
                timemodule.calculatediffer()

            elif user_option == 3:
                timemodule.customdate()

            elif user_option == 4:
                timemodule.stopwatch()

            elif user_option == 5:
                timemodule.countdown()

            elif user_option == 6:
                break

            else:
                print("Invalid choice!")

    elif user_option == 2:
        while True:
            print("\n1. Calculate Factorial")
            print("2. Solve Compound Interest")
            print("3. Trigonometric Calculations")
            print("4. Area of Geometric Shapes")
            print("5. Back to Main Menu")

            user_option = int(input("Enter your choice: "))

            if user_option == 1:
                MathModule.factorial()

            elif user_option == 2:
                MathModule.compound_interest()

            elif user_option == 3:
                MathModule.trigonometry()

            elif user_option == 4:
                MathModule.area_shapes()

            elif user_option == 5:
                break

            else:
                print("Invalid choice!")

    elif user_option == 3:

        while True:
            print("1. Generate Random Number")
            print("2. Generate Random List")
            print("3. Create Random Password")
            print("4. Generate Random OTP")
            print("5. Back to Main Menu")

            user_option = int(input("Enter your choice: "))

            if user_option == 1:
                randommodule.randomNumber()

            elif user_option == 2:
                randommodule.randomList()

            elif user_option == 3:
                randommodule.randomPassword()

            elif user_option == 4:
                randommodule.randomOtp()

            elif user_option == 5:
                break

            else:
                print("Invalid choice")
        
    elif user_option == 4:
        Unique_identifier.unique_ID()

    elif user_option == 5:
        while True:
            print("\nFile operations:")
            print("1. Create a new file")
            print("2. Write to a file")
            print("3. Read from a file")
            print("4. Append to a file")
            print("5. back to Main Menu")

            user_option = int(input("Enter your choice: "))

            if  user_option == 1:
                Filemodule.CreateFile()

            elif user_option == 2:
                Filemodule.writeFile()

            elif user_option == 3:
                Filemodule.readFile()

            elif user_option == 4:
                Filemodule.appendFile()

            elif user_option == 5:
                break

            else:
                print("Invalid Choice!")

    elif user_option == 6:
        ExplorreModule.dir_func()

    elif user_option == 7:
        print("Thanks for using Multi Utility Toolkit!")
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")