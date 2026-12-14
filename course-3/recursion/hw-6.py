def is_palindrome(lst):
    if lst == []: return True
    if len(lst) == 1: return True
    if lst[0] == lst[-1] and is_palindrome(lst[1:-2]): return True
    else: return False