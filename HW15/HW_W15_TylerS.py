#set up power
def power(base, exponent):
    #Base Case
    if exponent == 0:
        return 1
    else:
        #recursive case
        return base * power(base, exponent - 1)

def main():
    base = int(input("Enter Base:"))

    #get and validate exponent
    while True:
        try:
            exponent = int(input("Enter Exponent:"))

            if exponent >= 0:
                break
            else:
                print("Enter Exponent value 0 or greater.")

        except ValueError:
            print("Enter Exponent value 0 or greater.")

    #calculate and display result
    result = power(base, exponent)
    print(f"{base} raised to power {exponent} is equal to {result}")

if __name__ == "__main__":
    main()