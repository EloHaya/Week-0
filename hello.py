def greetings():
    name = input("What's your name? ").strip().title()
    first = (name.split( ) or ["world!"])[0]
    print(f"Hello, {first}.")

greetings()