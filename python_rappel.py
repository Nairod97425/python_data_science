# Les types de données
print(type(3.5))
 # Output: <class 'float'>

# Les listes
ma_liste = [1, 2, 3, 4, 5, 6, 7, 8, 'hello', 10.5]
ma_liste.append(2)
ma_liste.insert(5, "nouvelle")
ma_liste[0] = "a"
ma_liste[3:5] = [8, 10]
ma_liste[0:2] = []
ma_liste[3] = []
del ma_liste[3]
print(ma_liste)

# Les tuples
mon_tuple = (1, 2, 3, 4, 5)
print(mon_tuple[0])
print(type(mon_tuple))
print(mon_tuple)

# Les dictionnaires
mon_dictionnaire = {
    "Marie": 15, 
    "Thomas": 12, 
    "Julien": "absent", 
    "Elise": 9, 
    "Samuel": 17 
}
mon_dictionnaire["Julie"] = 9
mon_dictionnaire["Julien"] = 13
del mon_dictionnaire["Julie"]
print(mon_dictionnaire)
print(mon_dictionnaire["Samuel"])

for clé in mon_dictionnaire.keys():
    print(clé)

for valeur in mon_dictionnaire.values():
    print(valeur)

for clé, valeur in mon_dictionnaire.items():
    print(clé, valeur)

# Une addition 
print("Résultat de l'addition 5+3 :") 
print(5+3) 
# Une soustraction 
print("Résultat de la soustraction 5-3 :") 
print(5-3) 
# Une division 
print("Résultat de la division 10/3 :") 
print(10/3) 
print("Le reste de la division 10/3 :") 
print(10 % 3) 

print(1 == 1) 
print(1 != 1) 
print(5 > 3) 
print(10 >= 10) 
print(3 <= 2) 

ma_variable1 = 2
ma_variable2 = 6
ma_variable3 = "hello"

if ma_variable1 == 2 and (ma_variable3 == "hello"):
    print("Ta comparaison est vraie !") 
else: 
    print("Ta comparaison est fausse !") 

if (ma_variable1 > ma_variable2) or (ma_variable3 == "hello"):
    print("Ta comparaison est vraie !")
else:
    print("Ta comparaison est fausse !")

mes_nombres = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(mes_nombres)

for nombres in mes_nombres:
    print(nombres * 2)