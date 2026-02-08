from __future__ import annotations


def calculate(first: float, operator: str, second: float) -> float:
    """Return the result of applying an operator to two numbers."""
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            raise ValueError("Cannot divide by zero.")
        return first / second
    raise ValueError("Unsupported operator. Use one of: +, -, *, /.")


def main() -> None:
    print("Simple Calculator")
    print("Type expressions as: number operator number (example: 12.5 * 3)")
    print("Type 'q' to quit.")

    while True:
        expression = input("> ").strip()
        if expression.lower() in {"q", "quit", "exit"}:
            print("Bye!")
            return

        parts = expression.split()
        if len(parts) != 3:
            print("Invalid format. Use: number operator number")
            continue

        left_raw, operator, right_raw = parts
        try:
            left = float(left_raw)
            right = float(right_raw)
            result = calculate(left, operator, right)
        except ValueError as error:
            print(f"Error: {error}")
            continue

        if result.is_integer():
            print(int(result))
        else:
            print(result)


if __name__ == "__main__":
    main()
