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

pokracovat = True
while pokracovat:
    volba = input("Jaký obrazec chceš vykreslit? [c, cn]")
    if volba == "c":
        ctverec()
    elif volba == "cn":
        ctverec_duty()
    else:
        print("Neplatný výběr! Vyber z [c, cn]")
    odpoved = input("Chceš vykreslit další obrazec? [ano / ne]: ")
    if odpoved != "ano":
        pokracovat = False
print("Děkuji za použití programu")