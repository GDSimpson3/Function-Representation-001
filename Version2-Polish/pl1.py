# [^,+,*,2,x,*,3,y,*,2,z]

from enum import Enum


DatasetPl = ['^','+','*',2,'x','*',3,'y','*',2,'z']

# for index, item in enumerate(DatasetPl):
    # print(item)
    
class FunctionFlag(Enum):
    EXP = "^"
    MUL = "*"
    ADD = "+"
    
Variables = ['x','y','z']
    
# def RootRecursion(DataPL):
#     FirstChar = DataPL[0]
    
#     print(FirstChar)
    
def toString(tokens):
    stack = []
    
    # Operators and their "arity" (number of arguments)
    binary_ops = ['+', '-', '*', '/', '^']
    unary_ops = ['sin', 'cos', 'tan', 'ln', 'exp']
    
    print(tokens)

    # Process from right to left
    for token in reversed(tokens):
        print(f'SYM---{token}')
        if token in binary_ops:
            # Pop two operands for binary
            op1 = stack.pop()
            op2 = stack.pop()
            # Construct infix string
            new_expr = f"({op1} {token} {op2})"
            stack.append(new_expr)
            
        elif token in unary_ops:
            # Pop one operand for unary
            op1 = stack.pop()
            # Construct function string
            new_expr = f"{token}({op1})"
            stack.append(new_expr)
            
        else:
            # It's a number or variable (Leaf node)
            stack.append(str(token))
            
    return stack[0]

# Example usage:
# ln(x^2 + 1) in Prefix: ['ln', '+', '^', 'x', 2, 1]
expression = ['ln', '+', '^', 'x', 2, 1]
print(toString(DatasetPl)) 
# Output: ln((x ^ 2) + 1)
        
   
   
    
    
# print(RootRecursion(DatasetPl))

