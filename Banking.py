import time

# Sample data for accounts and transactions

ACCOUNTS = {
    "Cheque": {"balance": 1200.00, "transactions": [("Deposit", 500.0), ("Coffee", -3.5)]},
    "Savings": {"balance": 5020.75, "transactions": [("Interest", 20.75)]},
    "Credit Card": {"balance": -250.40, "transactions": [("Groceries", -50.0)]},
    "Loan": {"balance": -1500.00, "transactions": [("Payment", -100.0)]},
}
beneficiaries = {}

def require_pin():
    while True:
        success = False
        for attempt in range(1, 4):  # 3 tries to enter PIN
            pin = input("Enter 5-digit PIN: ").strip()
            if pin.isdigit() and len(pin) == 5:
                print("PIN accepted.\n")
                success = True
                break
            else:
                remaining = 3 - attempt
                print(f"Invalid PIN. Enter exactly 5 digits. ({remaining} tries left)")
        if success:
            return True
        print("Too many failed attempts. Wait 7 seconds to try again...\n")
        time.sleep(7)

def show_overview():
    print("\n-- Overview --")
    total = 0.0
    for name, data in ACCOUNTS.items():
        bal = data["balance"]
        print(f"{name}: ${bal:,.2f}")
        total += bal
    print(f"Net total: ${total:,.2f}")
    print("\nRecent transactions:")

    for name, data in ACCOUNTS.items():
        tx = data["transactions"][-2:]  # last 2
        for t in tx:
            print(f"{name}: {t[0]} {t[1]:+.2f}")
    print()

def list_accounts():
    print("\n-- Accounts --")
    for i, name in enumerate(ACCOUNTS.keys(), start=1):
        print(f"{i}. {name} - ${ACCOUNTS[name]['balance']:,.2f}")
    print("0. Back")

    choice = input("Select account to view details or 0: ").strip()
    if choice == "0":
        return
    try:
        idx = int(choice) - 1
        acc_name = list(ACCOUNTS.keys())[idx]
    except Exception:
        print("Invalid selection.")
        return
    account_details(acc_name)

def account_details(name):
    acc = ACCOUNTS[name]
    print(f"\n-- {name} Details --")
    print(f"Balance: ${acc['balance']:,.2f}")
    print("Transaction history:")
    for t in acc["transactions"]:
        print(f" - {t[0]} {t[1]:+.2f}")
    print("\nCard management:")
    print("1. Freeze card (simulated)")
    print("2. Change limit (simulated)")
    print("0. Back")
    c = input("Choice: ").strip()
    if c == "1":
        print("Card frozen (simulated).")
    elif c == "2":
        new = input("Enter new limit amount: ").strip()
        print(f"New limit set to {new} (simulated).")
    else:
        return

def payments_menu():
    print("\n-- Payments --")
    print("1. Pay beneficiary")
    print("2. Add/manage beneficiaries")
    print("3. One-off payment")
    print("4. Schedule (not implemented)")
    print("0. Back")
    c = input("Choice: ").strip()
    if c == "1":
        pay_beneficiary()
    elif c == "2":
        manage_beneficiaries()
    elif c == "3":
        one_off_payment()
    else:
        return

def manage_beneficiaries():
    print("\n-- Beneficiaries --")
    if not beneficiaries:
        print("No beneficiaries.")
    else:
        for k, v in beneficiaries.items():
            print(f"{k}: {v}")
    print("1. Add beneficiary")
    print("0. Back")
    c = input("Choice: ").strip()
    if c == "1":
        name = input("Beneficiary name: ").strip()
        acct = input("Account/details: ").strip()
        beneficiaries[name] = acct
        print("Beneficiary added.")

def pay_beneficiary():
    if not beneficiaries:
        print("No beneficiaries. Add one first.")
        return
    print("Beneficiaries:")
    names = list(beneficiaries.keys())
    for i, n in enumerate(names, start=1):
        print(f"{i}. {n} -> {beneficiaries[n]}")
    try:
        sel = int(input("Select beneficiary: ").strip()) - 1
        ben = names[sel]
    except Exception:
        print("Invalid selection.")
        return
    amount = float(input("Amount to pay: ").strip())
    # debit from Cheque if sufficient (simple logic)
    if ACCOUNTS["Cheque"]["balance"] >= amount:
        ACCOUNTS["Cheque"]["balance"] -= amount
        ACCOUNTS["Cheque"]["transactions"].append((f"Pay {ben}", -amount))
        print(f"Paid ${amount:,.2f} to {ben}.")
    else:
        print("Insufficient Cheque balance.")

def one_off_payment():
    acct = input("From account (Cheque/Savings): ").strip().title()
    if acct not in ACCOUNTS:
        print("Invalid account.")
        return
    try:
        amount = float(input("Amount: ").strip())
    except ValueError:
        print("Invalid amount.")
        return
    ACCOUNTS[acct]["balance"] -= amount
    ACCOUNTS[acct]["transactions"].append(("One-off payment", -amount))
    print(f"Payment of ${amount:,.2f} made from {acct}.")

def transfers_menu():
    print("\n-- Transfers --")
    print("1. Transfer between your accounts")
    print("0. Back")
    c = input("Choice: ").strip()
    if c == "1":
        transfer_between_accounts()

def transfer_between_accounts():
    print("Accounts:")
    names = list(ACCOUNTS.keys())
    for i, n in enumerate(names, start=1):
        print(f"{i}. {n} - ${ACCOUNTS[n]['balance']:,.2f}")
    try:
        src = int(input("From (number): ").strip()) - 1
        dst = int(input("To (number): ").strip()) - 1
        amount = float(input("Amount: ").strip())
    except Exception:
        print("Invalid input.")
        return
    src_name = names[src]
    dst_name = names[dst]
    if ACCOUNTS[src_name]["balance"] >= amount:
        ACCOUNTS[src_name]["balance"] -= amount
        ACCOUNTS[dst_name]["balance"] += amount
        ACCOUNTS[src_name]["transactions"].append((f"Transfer to {dst_name}", -amount))
        ACCOUNTS[dst_name]["transactions"].append((f"Transfer from {src_name}", amount))
        print(f"Transferred ${amount:,.2f} from {src_name} to {dst_name}.")
    else:
        print("Insufficient funds in source account.")

def dashboard():
    while True:
        print("\n=== Dashboard ===")
        print("1. Overview")
        print("2. Accounts")
        print("3. Payments")
        print("4. Transfers")
        print("0. Logout / Exit")
        choice = input("Select an option: ").strip()
        if choice == "1":
            show_overview()
        elif choice == "2":
            list_accounts()
        elif choice == "3":
            payments_menu()
        elif choice == "4":
            transfers_menu()
        elif choice == "0":
            print("Logging out.")
            break
        else:
            print("Invalid choice.")

def main():
    print("Welcome to CLI Internet Banking (demo)\n")
    if require_pin():
        dashboard()
    print("Goodbye.")

if __name__ == "__main__":
    main()