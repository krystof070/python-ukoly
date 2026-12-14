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

def obdelnik_duty(stranaA, stranaB):
    radek = 0
    while radek < stranaB:
        if radek == 0 or radek == stranaB - 1:
            print ("*" * stranaA)
        else:
            print("*" + " " * (stranaA - 2) + "*")
        radek += 1

def levy_pravouhly_trojuhelnik(strana):
    radek = 0
    pocetZnaku = 1
    while radek < strana:
        print("*" * pocetZnaku)
        pocetZnaku += 1
        radek += 1

def pravy_pravouhly_trojuhelnik(strana):
    radek = 0
    pocetZnaku = 1
    while radek < strana:
        print(" " * (strana - pocetZnaku) + "*" * pocetZnaku)
        pocetZnaku += 1
        radek += 1

def rovnoramenny_trojuhelnik(strana):
    opakovaniCislo = strana - 1
    pocetHvezdSude = 2
    pocetHvezdLiche = 1
    if strana % 2 == 0:
        while opakovaniCislo > 0:
            print((opakovaniCislo // 2) * " " + pocetHvezdSude * "*" + (opakovaniCislo // 2) * " ")
            opakovaniCislo -= 2
            pocetHvezdSude += 2
    else:
        while opakovaniCislo >= 0:
            print((opakovaniCislo // 2) * " " + pocetHvezdLiche * "*" + (opakovaniCislo // 2) * " ")
            opakovaniCislo -= 2
            pocetHvezdLiche += 2

pokracovat = True
while pokracovat:
    volba = input("Jaký obrazec chceš vykreslit? [c, cn, o, on, tpl, tpp, tr]: ")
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
    elif volba == "on":
        stranaA = int(input("Jak dlouhá má být strana A?: "))
        stranaB = int(input("Jak dlouhá má být strana B?: "))
        obdelnik_duty(stranaA, stranaB)
    elif volba == "tpl":
        strana = int(input("Jak dlouhá má být strana?: "))
        levy_pravouhly_trojuhelnik(strana)
    elif volba == "tpp":
        strana = int(input("Jak dlouhá má být strana?: "))
        pravy_pravouhly_trojuhelnik(strana)
    elif volba == "tr":
        strana = int(input("Jak dlouhá má být strana?: "))
        rovnoramenny_trojuhelnik(strana) 
    else:
        print("Neplatný výběr! Vyber z [c, cn, o, on, tpl, tpp, tr]")
    odpoved = input("Chceš vykreslit další obrazec? [ano / ne]: ")
    if odpoved != "ano":
        pokracovat = False
print("Děkuji za použití programu")