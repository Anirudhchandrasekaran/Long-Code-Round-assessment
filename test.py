def salary_computation(ctc,n_of_leaves= 0,bonus = 0.4,):
    basicsalary = ctc * 0.5
    HRA = basicsalary * 0.4
    special_allowance = ctc - (basicsalary + HRA)
    PF_detection = basicsalary * 0.12
    net_salary = ctc + special_allowance - PF_detection
    if n_of_leaves > 0:
        net_salary = net_salary
    else:
        net_salary = net_salary - (basicsalary / 30) * n_of_leaves
    net_salary += net_salary*bonus
    return net_salary

class system():
    def fetch_employee_details(name, ctc, bank):
        return name, ctc, bank
    def generate_payslip(name, net_salary):
        print("Payslip has been generated.")
        return name, net_salary
    def distribute_payslip(name, net_salary):
        name1 = name 
        net_salary1 = net_salary
        if finance_officer.process_payroll(name1,net_salary1):
            print(f"Distributing payslip to {name} with net salary: {net_salary}")
            return True
            
        else:
            print(f"Payslip distribution for {name} failed due to payroll rejection.")
            return False
    def transfer_salary(name, net_salary, ctc, bank):
        if (system.flag_records(name, ctc, bank) == False):
            print(f"Transferring salary to {name} with net salary: {net_salary}")
            return True
        else:
            print(f"Salary transfer for {name} failed due to payroll rejection.")
            return False
        
    def flag_records(name, ctc, bank):
        name, ctc, bank = name, ctc, bank
        if bank == "invalid":
            print (name, "Flagged for review")
            return True
        else:
            print(name, "No issues detected")
            return False

    def block_dupe():
        if employee.update_salary_details():
            print("warning it has already updated for the period")
            return True
        else: 
            return False


class finance_officer():
    def process_payroll(name, net_salary):
        name2 = name
        net_salary2 = net_salary
        print(f"Processing payroll for {name2} with net salary: {net_salary2}")
        approve = input("Do you approve the payroll? (yes/no): ")
        if approve.lower() == "yes":
            print("Payroll approved.")
            return True
        else:
            print("Payroll rejected.")
            return False

class employee():
    def view_payslip():
        name, net_salary = system.generate_payslip()
        print(f"Payslip for {name}: Net Salary: {net_salary}")
    def update_salary_details():
        if system.distribute_payslip():
            print("Salary details updated successfully.")
            return True
        else:
            return False

class HR_manager():
    def choose_payroll():
        choosepayroll = input("which payroll period do you want to choose? (month/year): ")
        if choosepayroll == "month":
            name = input("Enter employee name: ")
            ctc = float(input("Enter employee CTC: "))
            bank = input("Enter employee bank details: ")
            system.fetch_employee_details(name,ctc,bank)
            monthly_salary = salary_computation(ctc) / 12
            name, net_salary = system.generate_payslip(name, monthly_salary)
            process = system.distribute_payslip(name,net_salary)
            if (process):
                system.transfer_salary(name,net_salary, ctc, bank)
            else:
                print(f"Salary transfer for {name} failed due to payroll rejection.")
        elif choosepayroll == "year":
            name, ctc, bank = system.fetch_employee_details()
            net_salary = salary_computation(ctc)
            system.generate_payslip(name, net_salary)
            system.distribute_payslip()
        else:print("Invalid payroll period. Please choose 'month' or 'year'.")

    def get_alerts():
        name, status = system.flag_records()
        print(f"Employee: {name}, Status: {status}")

HR_manager.choose_payroll()
