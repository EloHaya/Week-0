from datetime import datetime

def get_age():
    current_year = datetime.now().year
    birthday = int(input("What year did you were born? "))
    minimun_age = datetime.now().year - 18
    maximum_age = datetime.now().year - 120

    if birthday > minimun_age or birthday < maximum_age:
        print("Invalid age group.")
        return

    age = current_year - birthday
    print(f"You are {age} years old.")

get_age()