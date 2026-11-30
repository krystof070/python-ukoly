def cifra_na_znak(hodnota):
    if hodnota >= 0 and hodnota <= 9:
        return str(hodnota)
    elif hodnota == 10:
        return "A"
    elif hodnota == 11:
        return "B"
    elif hodnota == 12:
        return "C"
    elif hodnota == 13:
        return "D"
    elif hodnota == 14:
        return "E"
    elif hodnota == 15:
        return "F"
    else:
        return "?"

print (cifra_na_znak(-5))
print (cifra_na_znak(5))
print (cifra_na_znak(15))

def cifra_na_bin(hodnota): # tohle cely je blbe
    while hodnota >= 0:
        zbytek = hodnota % 2
        print("" + zbytek)
        hodnota //= 2
        if hodnota == 0:
            break

print(cifra_na_bin(4))