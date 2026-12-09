
#declared variables
gross = float(0)
net = float(0)
state_tax = float(0.056)
fed_tax = float(0.079)
rate = float(15)

gross_state_taxed = float(0)
gross_fed_taxed = float(0)

#employee array
employees = []

#payroll functions
def calculate_gross(rate, hours):
    return rate * hours

def calculate_state_tax(gross, state):
    return gross * state

def calculate_fed_tax(gross, fed):
    return gross * fed

def calculate_net(gross, state, fed):
    return gross - state - fed


#function to check for duplicate employees
def check_duplicate(Fname, Lname, ID):
    for employee in employees:

        if employee["ID"] == ID:
            return True

        if (employee["Fname"].lower() == Fname.lower() and
            employee["Lname"].lower() == Lname.lower()):
            return True

    return False


#input employee information
for i in range(10):

    #repeat prompts until employee is not a duplicate
    while True:

        print("")
        print(f"Enter Information for Employee #{i + 1}")
        print("--------------------------------")

        Fname = input("Enter First Name: ").strip()
        Lname = input("Enter Last Name: ").strip()
        ID = input("Enter ID: ").strip()

        #check for duplicate employee
        if check_duplicate(Fname, Lname, ID):
            print("")
            print("ERROR: This employee already exists!")
            print("Please re-enter employee information.")
            continue

        dependents = int(input("Enter num dependents: "))

        hours = float(-1)

        while hours < 0 or hours > 80:
            hours = float(input("Enter Hours worked: "))

            if hours > 80:
                print(" ")
                print("you aint got more than 80 hours dummy nice try")

                yon = input("Did you actually work more than 80 hours (Yes or No)? ")

                if yon.lower() == "yes":
                    print("I guess but I know you lyin")
                    break
                else:
                    print("Yeah thought so, enter your actual hours")

            elif hours < 0:
                print("you cant have less than 0 hours")
                print("")

            else:
                break

        #exit loop if employee information is valid
        break

    #calculate employee payroll
    gross = calculate_gross(rate, hours)
    gross_state_taxed = calculate_state_tax(gross, state_tax)
    gross_fed_taxed = calculate_fed_tax(gross, fed_tax)
    net = calculate_net(gross, gross_state_taxed, gross_fed_taxed)

    #store employee information in dictionary
    employee = {
        "Fname": Fname,
        "Lname": Lname,
        "ID": ID,
        "dependents": dependents,
        "hours": hours,
        "gross": gross,
        "state_tax": gross_state_taxed,
        "fed_tax": gross_fed_taxed,
        "net": net
    }

    #add employee to array
    employees.append(employee)


#print all employee information
print("")
print("========== EMPLOYEE PAYROLL ==========")

for employee in employees:

    print("")
    print("--------------------------------")
    print(f"First Name: {employee['Fname']}")
    print(f"Last Name: {employee['Lname']}")
    print(f"ID: {employee['ID']}")
    print(f"Dependents: {employee['dependents']}")
    print(f"Hours Worked: {employee['hours']}")
    print(f"Gross Pay: ${employee['gross']:.2f}")
    print(f"State Tax: ${employee['state_tax']:.2f}")
    print(f"Federal Tax: ${employee['fed_tax']:.2f}")
    print(f"Net Pay: ${employee['net']:.2f}")
