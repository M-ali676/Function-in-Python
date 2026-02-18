# Function in Python
#
# A function is a block of code that performs a specific task. It can take input, process it, and return an output. Functions help to organize code, make it reusable, and improve readability.
# Here's an example of a simple function in Python:
# def <function_name>(parameters):
#     # function body
#     return output
# Example of a function that adds two numbers:
def rafy():
    return ("hello, function called!")
print(rafy())
# In this example, we defined a function called `rafy` that takes no parameters and returns a string. We then called the function and printed its output.
# Functions can also take parameters to perform operations on them. Here's an example of a function that adds two numbers:
def add_numbers(a, b):
    return a + b
result = add_numbers(5, 3)
print(result)  # Output: 8
# In this example, the `add_numbers` function takes two parameters `a` and `b`, adds them together, and returns the result. We then call the function with the arguments `5` and `3`, and print the output, which is `8`.
# Functions can also have default parameter values. Here's an example:
def ali():
    print("This is ali function with default parameter value.")
def greet(name="Guest"):
    print(f"Hello, {name}!")
greet()  # Output: Hello, Guest!
greet("Alice")  # Output: Hello, Alice!
# In this example, the `greet` function has a default parameter value of "Guest". If we call the function without providing an argument, it will use the default value. If we provide an argument, it will use that instead.
# Functions can also return multiple values. Here's an example:
def calculate(a, b):
    sum_result = a + b
    product_result = a * b
    return sum_result, product_result
sum_value, product_value = calculate(5, 3)
print(f"Sum: {sum_value}, Product: {product_value}")  # Output: Sum: 8, Product: 15
# In this example, the `calculate` function returns both the sum and product of the two numbers. We then unpack the returned values into `sum_value` and `product_value` and print them.
# Functions can also be defined inside other functions, which are called nested functions. Here's an example:
def outer_function():
    def inner_function():
        return "This is the inner function."
    return inner_function()
print(outer_function())  # Output: This is the inner function.
# In this example, `inner_function` is defined inside `outer_function`. When we call `outer_function`, it calls `inner_function` and returns its result.
# Functions can also be assigned to variables and passed as arguments to other functions. Here's an example:
def say_hello():
    return "Hello!"
greet_function = say_hello
print(greet_function())  # Output: Hello!
def call_function(func):
    return func()
print(call_function(say_hello))  # Output: Hello!
# In this example, we assign the `say_hello` function to the variable `greet_function` and call it. We also define a function `call_function` that takes another function as an argument and calls it. We then pass `say_hello` to `call_function`, which executes it and returns the result.
# Functions are a fundamental part of programming and are used to break down complex problems into smaller, manageable pieces. They allow for code reuse and help to improve the structure and readability of your code.    
