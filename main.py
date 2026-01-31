def all_substrings_bitwise(s):
    n = len(s)
    substrings = []

  
    for mask in range(1, 1 << n):
        temp = ""
        started = False
        valid = True

        for i in range(n):
            if mask & (1 << i):
                if not started:
                    started = True
                temp += s[i]
            else:
                
                if started:
                    valid = False
                    break

        if valid:
            substrings.append(temp)

    return substrings
