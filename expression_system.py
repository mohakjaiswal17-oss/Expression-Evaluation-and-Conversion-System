import math

def precedence(op):
    if op == '^':
        return 3
    elif op in '*/%':
        return 2
    elif op in '+-':
        return 1
    return 0

def is_right_associative(op):
    return op == '^'

def tokenize(expression):
    tokens = []
    i = 0

    while i < len(expression):
        ch = expression[i]

        if ch.isspace():
            i += 1
            continue

        if ch.isdigit() or ch == '.':
            number = ''
            dots = 0

            while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                if expression[i] == '.':
                    dots += 1
                if dots > 1:
                    raise ValueError("Invalid number!")
                number += expression[i]
                i += 1

            if number == '.' or not any(c.isdigit() for c in number):
                raise ValueError("Invalid number!")

            tokens.append(number)

        elif ch.isalpha() or ch == '_':
            word = ''

            while i < len(expression) and (expression[i].isalnum() or expression[i] == '_'):
                word += expression[i]
                i += 1

            tokens.append(word)

        elif ch in '()+-*/%^':
            tokens.append(ch)
            i += 1

        else:
            raise ValueError("Invalid character in expression!")

    return tokens

def infix_to_postfix(expression):
    tokens = tokenize(expression)
    stack = []
    output = []
    expect_operand = True

    if not tokens:
        raise ValueError("Expression cannot be empty!")

    for token in tokens:
        if token not in '+-*/%^()':
            if not expect_operand:
                raise ValueError("Invalid expression!")

            output.append(token)
            expect_operand = False

        elif token == '(':
            if not expect_operand:
                raise ValueError("Invalid expression!")

            stack.append(token)

        elif token == ')':
            if expect_operand:
                raise ValueError("Invalid expression!")

            while stack and stack[-1] != '(':
                output.append(stack.pop())

            if not stack:
                raise ValueError("Mismatched parentheses!")

            stack.pop()
            expect_operand = False

        else:
            if expect_operand:
                raise ValueError("Invalid expression!")

            while stack and stack[-1] != '(':
                top = stack[-1]

                if (precedence(top) > precedence(token) or
                    (precedence(top) == precedence(token) and
                    not is_right_associative(token))):
                    output.append(stack.pop())
                else:
                    break

            stack.append(token)
            expect_operand = True

    if expect_operand:
        raise ValueError("Incomplete expression!")

    while stack:
        if stack[-1] == '(':
            raise ValueError("Mismatched parentheses!")

        output.append(stack.pop())

    return output

def infix_to_prefix(expression):
    postfix = infix_to_postfix(expression)
    stack = []

    for token in postfix:
        if token in '+-*/%^':
            if len(stack) < 2:
                raise ValueError("Invalid expression!")

            b = stack.pop()
            a = stack.pop()
            stack.append([token] + a + b)

        else:
            stack.append([token])

    if len(stack) != 1:
        raise ValueError("Invalid expression!")

    return stack[0]

def calculate(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            raise ZeroDivisionError("Division by zero!")
        return a / b
    elif op == '%':
        if b == 0:
            raise ZeroDivisionError("Division by zero!")
        return a % b
    elif op == '^':
        result = a ** b

        if isinstance(result, complex):
            raise ValueError("Complex results are not supported!")

        if not math.isfinite(result):
            raise ValueError("Result is too large or undefined!")

        return result

def evaluate_postfix(expression):
    tokens = tokenize(expression)
    stack = []

    for token in tokens:
        if token in '+-*/%^':
            if len(stack) < 2:
                raise ValueError("Invalid postfix expression!")

            b = stack.pop()
            a = stack.pop()
            stack.append(calculate(a, b, token))

        else:
            try:
                stack.append(float(token))
            except ValueError:
                raise ValueError("Only numeric operands are allowed!")

    if len(stack) != 1:
        raise ValueError("Invalid postfix expression!")

    return stack[0]

def evaluate_prefix(expression):
    tokens = tokenize(expression)
    stack = []

    for token in reversed(tokens):
        if token in '+-*/%^':
            if len(stack) < 2:
                raise ValueError("Invalid prefix expression!")

            a = stack.pop()
            b = stack.pop()
            stack.append(calculate(a, b, token))

        else:
            try:
                stack.append(float(token))
            except ValueError:
                raise ValueError("Only numeric operands are allowed!")

    if len(stack) != 1:
        raise ValueError("Invalid prefix expression!")

    return stack[0]

def display_menu():
    print("\n====================================")
    print("    EXPRESSION EVALUATION SYSTEM")
    print("====================================")
    print("1. Infix to Postfix Conversion")
    print("2. Infix to Prefix Conversion")
    print("3. Evaluate Postfix Expression")
    print("4. Evaluate Prefix Expression")
    print("5. Exit")
    print("====================================")

def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            expression = input("Enter Infix Expression: ")
            try:
                result = infix_to_postfix(expression)
                print("Postfix Expression:", " ".join(result))
            except (ValueError, ZeroDivisionError) as e:
                print("Error:", e)

        elif choice == '2':
            expression = input("Enter Infix Expression: ")
            try:
                result = infix_to_prefix(expression)
                print("Prefix Expression:", " ".join(result))
            except (ValueError, ZeroDivisionError) as e:
                print("Error:", e)

        elif choice == '3':
            expression = input("Enter Postfix Expression: ")
            try:
                result = evaluate_postfix(expression)
                print("Result:", result)
            except (ValueError, ZeroDivisionError, OverflowError) as e:
                print("Error:", e)

        elif choice == '4':
            expression = input("Enter Prefix Expression: ")
            try:
                result = evaluate_prefix(expression)
                print("Result:", result)
            except (ValueError, ZeroDivisionError, OverflowError) as e:
                print("Error:", e)

        elif choice == '5':
            print("\nThank you for using the system!")
            break

        else:
            print("\nInvalid choice! Please select from 1 to 5.")

if __name__ == "__main__":
    main()
