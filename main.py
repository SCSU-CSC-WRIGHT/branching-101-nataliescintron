 #"""There are 3 errors in this code. Please use your own ability to find them all. Consider this a Python refresher."""
def main():
    total = 0
    print("Type in 5 numbers for running total of all ")
    for i in range(5):
     number = int(input("Enter a number: "))
     total += number

    print(f"The running total is: {total} ")
main()
