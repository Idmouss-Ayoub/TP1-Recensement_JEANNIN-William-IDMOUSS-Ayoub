import matplotlib.pyplot as plt
import numpy as np
from csv import reader

print()

def lecture(date):
    annee = str(date)
    communes = []
    
    if annee == '2008' or annee == '2016':
        with open(f'donnees_{annee}.csv', newline = '', encoding = 'utf-8') as fichier_csv:
            contenu = reader(fichier_csv, delimiter = ',')
            for ligne in contenu:
                communes.append(ligne)
            
        # Index 2 : Code département, Index 5 : Code commune, Index 9 : Population totale
        communes = [[communes[i+1][2] + communes[i+1][5], int(communes[i+1][9])] for i in range(len(communes)-1) if len(communes[i+1][2] + communes[i+1][5]) <= 5]
        
    elif annee == '2021':
        with open(f'donnees_{annee}.csv', newline = '', encoding = 'utf-8') as fichier_csv:
            contenu = reader(fichier_csv, delimiter = ';')
            for ligne in contenu:
                communes.append(ligne)
            
        # Index 2 : Code département + commune, Index 5 : Population totale
        communes = [[communes[i+1][2], int(communes[i+1][5])] for i in range(len(communes)-1)]
        
    elif annee == '2023':
        with open(f'donnees_{annee}.csv', newline = '', encoding = 'utf-8') as fichier_csv:
            contenu = reader(fichier_csv, delimiter = ';')
            for ligne in contenu:
                communes.append(ligne)
            
        # Index 2 : Code département, Index 5 : Code commune, Index 10 : Population totale
        communes = [[communes[i+1][2] + communes[i+1][5], int(communes[i+1][10])] for i in range(len(communes)-1) if len(communes[i+1][2] + communes[i+1][5]) <= 5]
        
    return communes

communes_2008 = lecture(2008)
communes_2016 = lecture(2016)
communes_2021 = lecture(2021)
communes_2023 = lecture(2023)

metadonnees = []
with open('metadonnees_communes.csv', newline = '', encoding = 'utf-8') as fichier_csv:
    lecteur = reader(fichier_csv, delimiter = ';')
    for ligne in lecteur:
        metadonnees.append(ligne)

metadonnees = [[metadonnees[i+1][2], metadonnees[i+1][3]] for i in range(len(metadonnees)-1)]

commune_choisi = str(input("""Choisissez une commune dont vous voulez voir le graphique de l'évolution de la population totale entre 2008 et 2023.

[>] """).lower())

for element in metadonnees:
    if str(element[1].lower()) == commune_choisi:
        numero_commune = str(element[0])
        
for element in communes_2008:
    if str(element[0].lower()) == numero_commune:
        population_2008 = str(element[1])
        
for element in communes_2016:
    if str(element[0].lower()) == numero_commune:
        population_2016 = str(element[1])
        
for element in communes_2021:
    if str(element[0].lower()) == numero_commune:
        population_2021 = str(element[1])
        
for element in communes_2023:
    if str(element[0].lower()) == numero_commune:
        population_2023 = str(element[1])
        
dates=[2008,2016,2021,2023]
habitants = [population_2008,population_2016,population_2021,population_2023]

plt.plot(dates,habitants,color='b')
plt.title(f"Population de {commune_choisi}")
plt.ylabel('Population')
plt.xlabel('Années')
plt.gca().invert_yaxis()
plt.show()