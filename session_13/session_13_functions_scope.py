# Session 13: Functions Practice and Scope
# Student: Muhammad Haris

def greet_local():
    message = "Hello Haris"
    print(message)

greet_local()


name = "Muhammad Haris"

def greet_global():
    print("Hello", name)

greet_global()
print(name)


name = "Haris"

def show_name():
    name = "Ali"
    print("Inside function:", name)

show_name()
print("Outside function:", name)


count = 10

def update_count():
    global count
    count = 20

update_count()
print(count)


def show_message():
    message = "Hello Python"
    print(message)

show_message()
