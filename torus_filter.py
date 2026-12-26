def gate(chunk, scar, cut):
    res = sum(a*b for a, b in zip(chunk, scar))
    norm = sum(b*b for b in scar)
    if norm == 0:
        return 0
    score = res / norm
    if score > cut:
        return 1
    return 0

scar = [1, 0, 1, 0, 1]
print(gate([0, 0, 0, 0, 0], scar, 0.1))
print(gate([1, 1, 1, 1, 1], scar, 0.1))
    
