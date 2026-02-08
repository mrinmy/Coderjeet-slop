

def main():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        total = a + b
        print(f"Sum: {total}")
    except ValueError:
        print("Please enter valid numbers.")

if __name__ == "__main__":
    main()