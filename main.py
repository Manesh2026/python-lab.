from utils import square, is_even, celsius_to_fahrenheit
def main():
    # 2. Prompt for name and print greeting
    name = input("Enter your name: ")
    print(greet(name))
def main():
    # 2. Prompt for name and print greeting
    name = input("Enter your name: ")
    print(greet(name))

def main():
    # Prompt the user for a number
    user_input = input("Enter a number: ")

    # Convert the input string to a float so we can do math with it
    number = float(user_input)

    # Print the square
    print(f"\nThe square of {number} is {square(number)}.")

    # Print whether it is even or odd
    if is_even(number):
        print(f"{number} is Even.")
    else:
        print(f"{number} is Odd.")

    # Print the Fahrenheit equivalent
    print(f"{number}°C is equal to {celsius_to_fahrenheit(number)}°F.")

if __name__ == "__main__":
    main()

