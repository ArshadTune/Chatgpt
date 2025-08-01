# Simple Python code to calculate factorial of a number

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

# Test the function
if __name__ == "__main__":
    num = 5  # You can change this number to test with other values
    print(f"Factorial of {num} is {factorial(num)}")
