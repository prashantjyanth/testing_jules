import sys

def add(a, b):
    return a + b

if __name__ == "__main__":
    if len(sys.argv) == 3:
        try:
            a = float(sys.argv[1])
            b = float(sys.argv[2])
            print(add(a, b))
        except ValueError:
            print("Please provide valid numbers.")
    else:
        print("Usage: python add.py <num1> <num2>")
