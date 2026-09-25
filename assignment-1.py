# Section 1: Variables and Types

name = "Paz"
age = 1
height = 1.3
is_student = False

print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))

# Section 2: User Input and Math

name = input("What is your name?")
age = 2026 - int(input("What year were you born?"))

print(f"Hello {name.capitalize()}! You are approximately {age} years old.")

# Section 3

dog_toy_price = float(input("How much does the dog toy cost?"))
quantity = float(input("How many will you buy?"))
total_cost = dog_toy_price * quantity
print(f"${total_cost:.2f}")

# Section 4

print("===========================")
print("        RECEIPT            ")
print("===========================")
print("Item:         Dog Toy")
print(f"Price:        ${dog_toy_price:.2f}")
print(f"Quantity:     {int(quantity)}")
print("---------------------------")
print(f"Total:        ${total_cost:.2f}")
print("===========================")

# Section 5

name = input("What is your name?").title()
hometown = input("In what town were you born?").title()
hobby = input("What is your favorite hobby?").title()
fun_fact = input("What is a fun fact about you?").capitalize()
age = 2026 - int(input("What year were you born?"))

print("╔══════════════════════════════╗")
print(f"        PROFILE: {name}")
print("╚══════════════════════════════╝")
print(f"Hometown:      {hometown}")
print(f"Hobby:         {hobby}")
print(f"Fun Fact:      {fun_fact}")
print(f"Age:           {age}")
