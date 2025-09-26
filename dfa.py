def ends_with_a(text):
    return "Accepted" if indx0(text) else "Rejected"
    

def indx0(text):
    if(text[0]) == 'b':
        if len(text) == 1:
        
            return False
        else:
            return indx0(text[1:])
    elif(text[0]) == 'a':
        if len(text) == 1:
            return True
        else:
            return indx1(text[1:])
    else:
        return False
        
def indx1(text):
    if(text[0]) == 'a':
        if len(text) == 1:
            return True
        else:
            return indx1(text[1:])
    elif(text[0]) == 'b':
        if len(text) == 1:
            return False
        else:

            return indx0(text[1:])
    else:
        return False

print(ends_with_a("babababbababbaa")) 
