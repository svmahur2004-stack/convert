import sys

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python c_to_f.py <celsius>")
        sys.exit(1)

    c = float(sys.argv[1])
    print("Fahrenheit:", celsius_to_fahrenheit(c))
