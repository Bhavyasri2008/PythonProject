
import matplotlib.pyplot as plt

def get_user_input():
    principal = float(input("Enter Loan Amount: "))
    rate = float(input("Enter Annual Interest Rate (%): "))
    tenure = int(input("Enter Loan Tenure (in months): "))
    
    prepay_choice = input("Do you want to add prepayment? (yes/no): ").lower()
    prepayment = 0
    
    if prepay_choice == "yes":
        prepayment = float(input("Enter Prepayment amount per month: "))
    
    return principal, rate, tenure, prepayment


def validate_input(principal, rate, tenure):
    if principal <= 0:
        print("Invalid Loan Amount!")
        return False
    if rate < 0:
        print("Invalid Interest Rate!")
        return False
    if tenure <= 0:
        print("Invalid Tenure!")
        return False
    return True


def calculate_emi(principal, rate, tenure):
    monthly_rate = rate / (12 * 100)
    
    if monthly_rate == 0:
        return principal / tenure
    
    emi = (principal * monthly_rate * (1 + monthly_rate) ** tenure) / ((1 + monthly_rate) ** tenure - 1)
    return emi


def calculate_total_interest(principal, emi, tenure):
    total_payment = emi * tenure
    total_interest = total_payment - principal
    return total_interest


def apply_prepayment(emi, prepayment):
    return emi + prepayment


def display(principal, rate, tenure, emi, total_interest, final_emi):
    print("\n========== EMI DETAILS ==========")
    print("Loan Amount       :", principal)
    print("Interest Rate     :", rate, "%")
    print("Tenure            :", tenure, "months")
    print("Monthly EMI       :", round(emi, 2))
    print("Prepayment Added  :", round(final_emi - emi, 2))
    print("Final Monthly Pay :", round(final_emi, 2))
    print("Total Interest    :", round(total_interest, 2))

def plot_pie_chart(principal, total_interest):
    labels = ['Principal Amount', 'Total Interest']
    values = [principal, total_interest]

    plt.figure()
    plt.pie(values, labels=labels, autopct='%1.1f%%')
    plt.title("Loan Payment Breakdown")
    plt.show()

def plot_bar_chart(principal, total_interest, emi, tenure):
  total_payment = emi * tenure

  labels = ['Principal', 'Interest', 'Total Payment']
  values = [principal, total_interest, total_payment]

  plt.figure()
  plt.bar(labels, values)
  plt.title("Loan Comparison Chart")
  plt.xlabel("Components")
  plt.ylabel("Amount")
  plt.show()

def main():
    principal, rate, tenure, prepayment = get_user_input()

    if not validate_input(principal, rate, tenure):
        return

    emi = calculate_emi(principal, rate, tenure)
    total_interest = calculate_total_interest(principal, emi, tenure)
    final_emi = apply_prepayment(emi, prepayment)

    display(principal, rate, tenure, emi, total_interest, final_emi)

    # Show Pie Chart
    plot_pie_chart(principal, total_interest)
    plot_bar_chart(principal, total_interest, emi, tenure)


if __name__ == "__main__":
    main()

