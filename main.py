def display_menu():
    """Display the calculator menu."""
    print("\n" + "=" * 40)
    print("       SIMPLE CALCULATOR")
    print("=" * 40)
    print("  1. Addition       (+)")
    print("  2. Subtraction    (-)")
    print("  3. Multiplication (*)")
    print("  4. Division       (/)")
    print("  5. Modulus        (%)")
    print("  6. Power          (**)")
    print("  0. Exit")
    print("=" * 40)


def get_number(prompt):
    """
    Safely get a numeric input from the user.
    Demonstrates: while loop + continue + break pattern
    """
    while True:  # Infinite loop — exits via break
        user_input = input(prompt).strip()
        if user_input == "":
            print("  [!] Input cannot be empty. Try again.")
            continue  # Skip rest of loop body, re-prompt
        try:
            return float(user_input)  # break is implicit on successful return
        except ValueError:
            print(f"  [!] '{user_input}' is not a valid number. Try again.")
            continue  # Skip, go back to top of loop


def calculate(choice, a, b):
    """
    Perform the selected operation.
    Demonstrates: if-elif-else logical branching
    """
    if choice == 1:
        result = a + b
        operator = "+"
    elif choice == 2:
        result = a - b
        operator = "-"
    elif choice == 3:
        result = a * b
        operator = "*"
    elif choice == 4:
        if b == 0:  # Nested if inside elif
            return None, "/"
        result = a / b
        operator = "/"
    elif choice == 5:
        if b == 0:
            return None, "%"
        result = a % b
        operator = "%"
    elif choice == 6:
        result = a ** b
        operator = "**"
    else:
        return None, "?"  # Fallback — should never reach here

    return result, operator


def show_multiplication_table(n):
    """
    Print multiplication table up to n x 10.
    Demonstrates: nested loops
    """
    print(f"\n  Multiplication table for {n}:")
    print("  " + "-" * 30)

    for i in range(1, 6):  # Outer loop: rows 1..5
        row = ""
        for j in range(1, 4):  # Inner loop: columns 1..3
            product = i * n * j
            row += f"  {n} x {i} x {j} = {product:<6}"
        print(row)

    print("  " + "-" * 30)


def history_summary(history):
    """
    Print history, skipping division-by-zero entries.
    Demonstrates: for loop + continue
    """
    print("\n  Calculation History:")
    print("  " + "-" * 30)

    if not history:
        print("  (no calculations yet)")
        return

    for i, entry in enumerate(history, start=1):
        if entry.get("error"):
            continue  # Skip error entries in summary
        print(f"  {i}. {entry['expression']} = {entry['result']}")

    print("  " + "-" * 30)


def main():
    """
    Main program loop.
    Demonstrates: while True (infinite loop) broken by user choice
    """
    history = []
    session_count = 0

    print("\nWelcome to the Python Control Flow Calculator!")
    print("This program demonstrates: if-elif-else, nested loops,")
    print("break, continue, and infinite loop control.\n")

    # ── MAIN LOOP (Infinite loop — exits only via break) ──────────────────
    while True:
        display_menu()

        # ── GET MENU CHOICE ───────────────────────────────────────────────
        try:
            choice = int(input("  Enter choice (0-6): ").strip())
        except ValueError:
            print("  [!] Please enter a number between 0 and 6.")
            continue  # Back to top of main loop

        # ── EXIT CONDITION ────────────────────────────────────────────────
        if choice == 0:
            history_summary(history)
            print(f"\n  Total calculations performed: {session_count}")
            print("  Goodbye!\n")
            break  # Exit the infinite main loop

        # ── VALIDATE CHOICE ───────────────────────────────────────────────
        if choice not in range(1, 7):
            print("  [!] Invalid choice. Please enter 0 to 6.")
            continue  # Skip, re-show menu

        # ── GET OPERANDS ──────────────────────────────────────────────────
        print()
        a = get_number("  Enter first number  : ")
        b = get_number("  Enter second number : ")

        # ── PERFORM CALCULATION ───────────────────────────────────────────
        result, operator = calculate(choice, a, b)

        expression = f"{a} {operator} {b}"

        if result is None:
            print(f"\n  [!] Error: Division by zero — {expression} is undefined.")
            history.append({"expression": expression, "result": None, "error": True})
            continue  # Skip the result display, loop back

        print(f"\n  Result: {expression} = {result}")
        history.append({"expression": expression, "result": result, "error": False})
        session_count += 1

        # ── BONUS: Nested loop demo for multiplication ─────────────────────
        if choice == 3 and result != 0:  # Only for multiplication results
            show = input("\n  Show multiplication table? (y/n): ").strip().lower()
            if show == "y":
                show_multiplication_table(int(abs(a)))

    # ── END OF MAIN LOOP ───────────────────────────────────────────────────


# ── ENTRY POINT ────────────────────────────────────────────────────────────
if __name__ == "__main__":
    main()