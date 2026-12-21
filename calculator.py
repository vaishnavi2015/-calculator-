import math
def add(S,E):
    return S+E
def subtract(Y,C):
    return Y-C
def multiply(R,N):
    return R*N
def divide(L,K):
    return L/K
def squareroot(X):
    return float(math.sqrt(X))

def calculator():
    try:
        operation = input('please enter which operatiion you want to perform. Please choose add, subtract, multiply, divide or squareroot=>')
        if operation == 'squareroot':
            num_1 = int(input('please enter number to perform a calculatiion=>'))
            return squareroot(num_1)
        else:
            if operation == 'add':
                num_1 = int(input('please enter number to perform a calculatiion=>'))
                num_2 = int(input('please enter a different number to perform a calculatiion=>'))
                return add(num_1, num_2)
            elif operation == 'subtract':
                num_1 = int(input('please enter number to perform a calculatiion=>'))
                num_2 = int(input('please enter a different number to perform a calculatiion=>'))
                return subtract(num_1,num_2)
            elif operation == 'multiply':
                num_1 = int(input('please enter number to perform a calculatiion=>'))
                num_2 = int(input('please enter a different number to perform a calculatiion=>'))
                return multiply (num_1 ,num_2)
            elif operation == 'divide':
                num_1 = int(input('please enter number to perform a calculatiion=>'))
                num_2 = int(input('please enter a different number to perform a calculatiion=>'))
                return divide(num_1,num_2)
            else:
                print('please enter correct operation!')
                return calculator()
    except Exception as ex:
        print(ex)
print (calculator())