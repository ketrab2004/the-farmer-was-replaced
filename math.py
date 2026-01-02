# https://steamcommunity.com/app/2060160/discussions/0/4630357487253515910
# Newton's Method of Iterative Estimation
def sqrt(number, steps = 8):
    guess = number / 2
    for i in range(steps):
        adjustment = (guess ** 2 - number) / (2 * guess)
        if adjustment < 0.01:
            break
        guess -= adjustment
    return guess

def min(a,b):
     if a < b:
         return a
     return b
     
def max(a,b):
    if a < b:
        return b
    return a

def clamp(a,mi,ma):
    return min(ma, max(mi, a))

def is_even(a):
    return (a // 2) * 2 == a
