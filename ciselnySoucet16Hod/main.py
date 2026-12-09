def cf(x):
    x_text = str(x)
    soucet = 0
    i = 0

    while i < len(x_text):
        soucet += int(x_text[i])
        i += 1
    return  soucet

cislo = 154
while cislo >= 0:
    cislo = int(input("Zadej kladné celé číslo (záporné ukončí zadávání): "))
    print(f"Číslo {cislo} má ciferný součet {cf(cislo)}")
print("Konec programu.")