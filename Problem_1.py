print("Enter x to exit")

def evaluate(s):
    
    state = 'a'
    for ch in s:
        if state == 'a':
            if ch == '0':
                state = 'a'
            elif ch == '1':
                state = 'b'
        elif state == 'b':
            if ch == '0':
                state = 'f'
            elif ch == '1':
                state = 'a'
        elif state == 'f':
            if ch == '0':
                state = 'b'
            elif ch == '1':
                state = 'f'
    
    
    if state == 'f':
        print("Accepted.")
    else:
        print("Rejected.")

while True:
    s = input("Enter an input: ")
    if s == 'x':
        break
    elif not set(s).issubset({'0','1'}):
        print("Invalid input. Use only 0 and 1.")
    else:
        evaluate(s)
print("Enter x to exit")