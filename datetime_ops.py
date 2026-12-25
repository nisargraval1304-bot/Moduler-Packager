from datetime import datetime as dt
import time as t

class timemodule:

    def currenttime():
        current_moment = dt.now()
        formatted_time = current_moment.strftime("%Y-%m-%d %H:%M:%S")
        print(formatted_time)

    def calculatediffer():
        first_input = input("Enter first date (YYYY-MM-DD): ")
        second_input = input("Enter second date (YYYY-MM-DD): ")

        first_date = dt.strptime(first_input,"%Y-%m-%d")
        second_date = dt.strptime(second_input,"%Y-%m-%d")
        date_gap = second_date-first_date

        print(date_gap)

    def customdate():
        current_moment = dt.now()

        print("1. YYYY-MM-DD")
        print("2. DD-MM-YYYY")

        print("Select format to print date and time")

        format_option = int(input("Enter your choice: "))
        if format_option == 1:
            formatted_time = current_moment.strftime("%Y-%m-%d %H:%M:%S")
            print(formatted_time)

        elif format_option == 2:
            formatted_time_alt = current_moment.strftime("%d-%m-%Y %H:%M:%S")
            print(formatted_time_alt)

        else:
            print("Invalid number: ")

    def stopwatch():
        input("Press Enter to start stopwatch...")
        start_time = t.time()
        input("Press Enter to stop stopwatch...")
        stop_time = t.time()
        print("Elapsed Time:", round(stop_time - start_time, 2), "seconds")

    def countdown():
        seconds_left = int(input("Enter countdown time (seconds): "))
        while seconds_left:
            minutes_part, seconds_part = divmod(seconds_left, 60)
            print(f"{minutes_part:02}:{seconds_part:02}", end="\r")
            t.sleep(1)
            seconds_left -= 1
        print("Time's up!")