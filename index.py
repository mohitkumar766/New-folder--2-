def calculator(num1, num2, operator):
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 == 0:
            return "Error: Cannot divide by zero."
        return num1 / num2
    else:
        return "Error: Invalid operator."

# Example usage:
print(calculator(10, 5, '+'))  # Output: 15
print(calculator(10, 5, '/'))  # Output: 2.0
