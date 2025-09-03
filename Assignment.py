#  Even or odd
def evens_and_odds(n):
    if n % 2 == 0:
        return bin(n)[2:]
    else:
        return hex(n)[2:]
    
# Convert a String to a Number!
def string_to_number(s):
    return int(s)
    pass

# Vowel Count
def get_count(sentence):
    count = 0
    for i in sentence:
        if (i == "a" or i =="e" or i =="i" or i =="o" or i =="u"):
            count += 1
    return count
    pass

# Remove String Spaces
def no_space(x):
    #your code here
    return ''.join(x.split())

