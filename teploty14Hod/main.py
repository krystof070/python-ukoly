# program pro práci s teplotami
# *****************************

# funkce pro výpočet průměrné teploty za celé období
def prumerna_hodnota(seznam):
    i = 0
    pocet_teplot = len(seznam)
    soucet = 0
    while i < len(seznam):
        soucet += seznam[i]
        i += 1
    return soucet / pocet_teplot

# hlavní program
teploty = [8, 2.6, -0.5, 5.2, 7.4, 8.2, 6.3]
teploty.append(5.7)
teploty
print(teploty)
print(f"Průměrná teplota je {prumerna_hodnota(teploty)}")
teploty2 = [18, 16, 15, 12, 7.7, 8.2, 6.3, 2.4, 10.6]
print(f"Průměrná teplota je {prumerna_hodnota(teploty2)}")