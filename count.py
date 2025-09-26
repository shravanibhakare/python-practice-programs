def count_substring_loop_flag(string, substring, flag):
    count = 0
    i = 0
    len_sub = len(substring)
    
    while i <= len(string) - len_sub:
        if string[i:i + len_sub] == substring:
            count += 1
            if not flag:
                # to avoid overlapping
                i += len_sub
            else:
                #  to allow overlapping
                i += 1
        else:
            i += 1

    return count


string = "sgggsiengg"
substring = "gg"
print(count_substring_loop_flag(string, substring, True))  
print(count_substring_loop_flag(string, substring, False)) 

