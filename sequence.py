def unique_in_order(sequence):
    #Return an empty list if the sequence is empty
    if not sequence:
        return []
    #Initialise the first element in a sequence
    result = [sequence[0]]
    for item in sequence:
        """first A: new_list started as ['A']; 
        compare A vs new_list[-1] ('A')
         → equal → not appended
        B: B != 'A' → append → ['A','B']"""
        if item != result[-1]:
            result.append(item)

    return result
