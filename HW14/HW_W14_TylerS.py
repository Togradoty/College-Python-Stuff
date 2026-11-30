import employee

def main():
    #gets the employee's information
    name = input("Enter name of employee:")
    number = input("Enter the ID number of employee:")
    shift = int(input("Enter employee's shift(enter 1 for Day and 2 for Night):"))
    pay_rate = float(input("Enter employee's payrate:"))

    #creates the productionworker object
    worker = employee.ProductionWorker(name, number, shift, pay_rate)

    # Determines the employee's shift
    if worker.get_shift() == 1:
        shift_name = "Day"
    elif worker.get_shift() == 2:
        shift_name = "Night"
    else:
        shift_name = "Invalid shift"

    #displays the employee information
    print()
    print("Employee details are:")
    print()
    print(f"Employee name: {worker.get_name()}")
    print(f"Employee id number: {worker.get_number()}")
    print(f"Employee shift: {shift_name}")
    print(f"Employee payrate: ${worker.get_pay_rate()}")

if __name__ == "__main__":
    main()