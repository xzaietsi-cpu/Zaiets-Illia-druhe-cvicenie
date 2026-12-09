OPERATORS = ["+", "-", "*", "/"]


def to_infix(expr: str) -> str:
    stack = []
    for word in expr.split():
        if word in OPERATORS:
            right = stack.pop()
            left = stack.pop()
            stack.append(f"( {left} {word} {right} )")
        else:
            stack.append(word)
    return stack[-1] if stack else ""


def to_postfix(expr: str) -> str:
    stack = []
    result = []
    for word in expr.split():
        if word == "(":
            continue
        elif word in OPERATORS:
            stack.append(word)
        elif word == ")":
            result.append(stack.pop())
        else:
            result.append(word)
    return " ".join(result)

print(to_infix("1 2 + 3 *"))
print(to_postfix(to_infix("1 2 + 3 *")))
print(to_postfix("( 3 * ( 1 + 2 ) )"))
print(to_infix(to_postfix("( 3 * ( 1 + 2 ) )")))
