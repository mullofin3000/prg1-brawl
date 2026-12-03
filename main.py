import random

print("\033c", end="")

# Startvärdena väljer du själv.
spelare_hp = 100
fiende_hp = 50
bandage = 0
svärd = 0


# Ditt första kort börjar här.
spelare_namn = input("Vad heter du?  ")

print("Du vaknar i en öken mitt i ingenstans. Hur kom du hit? Varför är du här? Vad ska du göra nu? Är några frågor som du ställer dig själv.")
print("Lite här och där ligger det olika sorters vapen, du borde kanske ta något.")

print("\nDu ser ett gäng skorpioner gå på led åt samma håll och bestämmer dig för att följa efter. Utan att du märker går du in i en grotta och med en smäll blockeras ingången")
print("???: Ser man på, vad har mina skorpioner släpat hit idag då? Det spelar ingen roll vem du är, skorpioner, attackera dem!!\n    Ajdå.\n Innan skorpionerna når dig hittar du ett bortglömt svärd att använda.")
input()
print("\033c", end="")

while spelare_hp and fiende_hp >=0:
    
    print(f"\n{spelare_namn}  VS  Skorpioner\n {spelare_hp}      {fiende_hp}")
    fråga = input("\nVad gör du nu?\n 1. Slåss       2. Hela     3. Fly   4. Försvara").lower()
   
    if fråga == "3":
        print("\033c", end="")
        print("Du springer och gömmer dig bakom en stor låda en stund.")
        bandage = random.randint(1, 4)
        if bandage == 1:
            bandage += 1
            print("I ett hörn där du sitter hittar du ett bandage, bra och ha.\n\n Nu, back on track, slå ner skorpionerna.")
   
    elif fråga == "2":
        if bandage > 0:
            spelare_hp += 10
            bandage -= 1
            print("+10hp")
            print("\033c", end="")
        else:
            print("Kan inte hela")
            input
            print("\033c", end="")
    
    elif fråga == "1":
        print("\033c", end="")
        
        svärd = random.randint(3, 11)
        fiende_hp -= svärd
        fiende_attack = random.randint(1, 9)
        spelare_hp -= fiende_attack
        print(f"\nDu slår till den -{svärd}\nDen slår till dig -{fiende_attack}") 
        if fiende_hp <= 0:
            print("Du vann")
            break
        elif spelare_hp <= 0:
            print("Du dog")
            exit
    
    elif fråga == "4": 
        print("\033c", end="")
        
        fiende_attack = random.randint(1, 5)
        spelare_hp -= fiende_attack
        print(f"Du slår till den -{svärd}\nDen slår till dig -{fiende_attack}") 
        if fiende_hp <= 0:
            print("Du vann")
            break
    elif spelare_hp <= 0:
         print("Du dog")
         exit
    else:
        print("\033c", end="")
    
        
print("Du tar dig undan från skorpionerna men nu sitter du fast någon annanstans. Ånej")

        