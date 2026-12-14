def recursive_seq_search(key, lst):
    if lst == []: return False
    if lst[0] == key: return True
    return recursive_seq_search(key, lst[1:])