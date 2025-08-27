print("Enter x to exit")

def evaluate(s):
    state = 'q0' 

    for ch in s:
        if state == 'q0':
            if ch == 'a':
                state = 'q1'
            elif ch == 'b':
                state = 'q2'
        elif state == 'q1':
            if ch == 'a':
                state = 'q0'
            elif ch == 'b':
                state = 'q3'
        elif state == 'q2':
            if ch == 'a':
                state = 'q3'
            elif ch == 'b':
                state = 'q0'
        elif state == 'q3':
            if ch == 'a':
                state = 'q2'
            elif ch == 'b':
                state = 'q1'

    if state == 'q0': 
        print("Accepted.")
    else:
        print("Rejected.")

while True:
    s = input("Enter an input: ")
    if s == 'x':
        break
    elif not set(s).issubset({'a','b'}):
        print("Invalid input. Use only 'a' and 'b'.")
    else:
        evaluate(s)
