import time
Name=input("Enter your name: ")
Pin = ""
balance = float(1000000.00)

while True:
    success = False
    for attempt in range(1, 4):  # 3 tries
        user_input = input("enter PIN: ").strip()
        if user_input.isdigit() and len(user_input) == 4:
            print(f'Hello, {Name}!')
            print(f"Current balance: ${balance:,.2f}")
            success = True
            break
        else:
            remaining = 3 - attempt
            print(f"Invalid PIN. Please enter a 4-digit number. ({remaining} tries left)")
    if success:
        break
    print("Too many failed attempts. Waiting 10 seconds before you can try again...")
    time.sleep(10)

