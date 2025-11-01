royxat = [12, 5, -9, 0, 45, 15, 2]
son=royxat.copy()
royxot2=[]
while son:
    eng_kichik=son[0]
    for n in son:
        if n<eng_kichik:
            eng_kichik=n
    royxot2.append(eng_kichik)
    son.remove(eng_kichik)
print(royxot2)