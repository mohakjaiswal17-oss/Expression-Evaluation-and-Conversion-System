# Expression Evaluation & Conversion System

A menu-driven **Python DSA lab project** that converts mathematical expressions from infix notation to postfix and prefix notation and evaluates postfix and prefix expressions using the Stack data structure.

## Project Details

- **Language:** Python
- **Level:** Medium
- **Application type:** Console-based
- **Concept:** Data Structures and Algorithms
- **Data structure used:** Stack
- **Modules used:** `math`

## Features

1. Convert infix expressions into postfix notation.
2. Convert infix expressions into prefix notation.
3. Evaluate postfix expressions and display the result.
4. Evaluate prefix expressions and display the result.
5. Handle operator precedence and associativity.
6. Support parentheses in mathematical expressions.
7. Support multi-digit numbers and decimal values.
8. Detect invalid expressions, mismatched parentheses, and division by zero.

## Operators Supported

The program supports the following arithmetic operators:

| Operator | Operation | Precedence |
|---|---|---:|
| `^` | Exponentiation | 3 |
| `*` | Multiplication | 2 |
| `/` | Division | 2 |
| `%` | Modulus | 2 |
| `+` | Addition | 1 |
| `-` | Subtraction | 1 |

**Note:** Exponentiation (`^`) is treated as a right-associative operator.

## Expression Notations

The project works with three types of mathematical expressions:

| Notation | Example |
|---|---|
| Infix | `A + B` |
| Postfix | `A B +` |
| Prefix | `+ A B` |

### Example Conversion

**Infix Expression:**
```text
A + B * C
```

**Postfix Expression:**
```text
A B C * +
```

**Prefix Expression:**
```text
+ A * B C
```

## DSA Concepts Used

| Concept | Where it is used |
|---|---|
| Stack | Stores operators and operands during conversion and evaluation |
| Push Operation | Adds operators and operands to the stack |
| Pop Operation | Removes elements from the stack for processing |
| Operator Precedence | Determines the order of operations |
| Associativity | Handles operators with equal precedence |
| Infix to Postfix | Uses a stack to convert infix expressions into postfix |
| Infix to Prefix | Generates prefix notation using postfix conversion |
| Postfix Evaluation | Evaluates expressions by processing tokens from left to right |
| Prefix Evaluation | Evaluates expressions by processing tokens from right to left |

## Project Menu

When the program runs, it displays the following options:

```text
====================================
    EXPRESSION EVALUATION SYSTEM
====================================
1. Infix to Postfix Conversion
2. Infix to Prefix Conversion
3. Evaluate Postfix Expression
4. Evaluate Prefix Expression
5. Exit
====================================
```

## How to Run the Project

### Windows (Command Prompt / PowerShell)

Open the folder containing `DSA Project.py` and run:

```bash
python "DSA Project.py"
```

### Linux / macOS

```bash
python3 "DSA Project.py"
```

You can also open the Python file in Visual Studio Code or any Python-supported IDE and run it directly.

## How to Use

1. Run the Python program.
2. Select an option from 1 to 5.
3. Enter the mathematical expression when prompted.
4. View the converted expression or calculated result.
5. Select another operation if required.
6. Select **Exit** to close the application.

### Input Notes

- Use spaces between operands and operators for better readability.
- Multi-digit numbers and decimal values are supported.
- Variables such as `A`, `B`, and `C` are supported during expression conversion.
- Expression evaluation accepts numeric operands only.
- Use parentheses `()` to group mathematical expressions.
- Supported operators are `+`, `-`, `*`, `/`, `%`, and `^`.
- Unary operators such as `-5` are not supported.

## Error Handling

The program handles situations such as:

- Entering an empty expression.
- Entering invalid characters.
- Using mismatched parentheses.
- Entering an incomplete mathematical expression.
- Providing an invalid postfix or prefix expression.
- Attempting division or modulus by zero.
- Using non-numeric operands during expression evaluation.
- Generating complex or undefined results through exponentiation.

## Important Project Notes

- Python lists are used to implement stack operations.
- The `append()` method performs the push operation.
- The `pop()` method performs the pop operation.
- The `math` module is used to check whether calculation results are finite.
- A manual tokenizer is implemented using loops and string methods instead of regular expressions.
- The project is console-based and does not require a graphical interface.
- No external packages are required.

## Possible Future Improvements

- Implement a separate Stack class with `push()`, `pop()`, and `peek()` methods.
- Add support for unary operators.
- Support mathematical functions such as square root and logarithms.
- Add a graphical user interface.
- Display step-by-step expression conversion.
- Add more advanced mathematical operations.

## Conclusion

The Expression Evaluation & Conversion System demonstrates the practical application of the Stack data structure in mathematical expression processing. It combines infix-to-postfix conversion, infix-to-prefix conversion, and expression evaluation in a single menu-driven Python application.

Through this project, the concepts of stack operations, operator precedence, associativity, and expression parsing are implemented practically.

---

**Academic project:** DSA Lab  
**Project title:** Expression Evaluation & Conversion System  
**Programming language:** Python