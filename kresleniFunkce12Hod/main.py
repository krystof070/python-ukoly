def ctverec(strana):
    radek = 0
    while radek < strana:
        print("*" * strana)
        radek += 1

def ctverec_duty(strana):
    radek = 0
    while radek < strana:
        if radek == 0 or radek == strana - 1:
            print("*" * strana)
        else:
            print("*" + " " * (strana - 2) + "*")
        radek += 1

def obdelnik(stranaA, stranaB):
    radek = 0
    while radek < stranaB:
        print("*" * stranaA)
        radek += 1

pokracovat = True
while pokracovat:
    volba = input("Jaký obrazec chceš vykreslit? [c, cn, o]: ")
    if volba == "c":
        strana = int(input("Jak dlouhá má být strana?: "))
        ctverec(strana)
    elif volba == "cn":
        strana = int(input("Jak dlouhá má být strana?: "))
        ctverec_duty(strana)
    elif volba == "o":
        stranaA = int(input("Jak dlouhá má být strana A?: "))
        stranaB = int(input("Jak dlouhá má být strana B?: "))
        obdelnik(stranaA, stranaB)
    else:
        print("Neplatný výběr! Vyber z [c, cn, o]")
    odpoved = input("Chceš vykreslit další obrazec? [ano / ne]: ")
    if odpoved != "ano":
        pokracovat = False
print("Děkuji za použití programu")