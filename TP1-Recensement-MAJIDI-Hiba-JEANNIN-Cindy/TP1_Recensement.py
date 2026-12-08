
import csv

# Lecture des metadonnees des communes

communes = []
with open('metadonnees_communes.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    for row in reader:
        communes.append(row)

communes = [[communes[i+118][2], communes[i+118][3]] for i in range(len(communes)-121)]


# Lecture des donnees de 2008

communes_2008 = []
with open('donnees_2008.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')
    for row in reader:
        communes_2008.append(row)

communes_2008 = [[communes_2008[i+1][2]+communes_2008[i+1][5], int(communes_2008[i+1][9])] for i in range(len(communes_2008)-1)]


# Lecture des donnees de 2016

communes_2016 = []
with open('donnees_2016.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')
    for row in reader:
        communes_2016.append(row)

communes_2016 = [[communes_2016[i+1][2]+communes_2016[i+1][5], int(communes_2016[i+1][9])] for i in range(len(communes_2016)-1)]


# Lecture des donnees de 2021

communes_2021 = []
with open('donnees_2021.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    for row in reader:
        communes_2021.append(row)

communes_2021 = [[communes_2021[i+1][2], int(communes_2021[i+1][5])] for i in range(len(communes_2021)-1)]


# Lecture des donnees de 2023

communes_2023 = []
with open('donnees_2023.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    for row in reader:
        communes_2023.append(row)

communes_2023 = [[communes_2023[i+1][2]+communes_2023[i+1][5], int(communes_2023[i+1][10])] for i in range(len(communes_2023)-1)]


# Recherche des codes INSEE d'Auxerre et de Nevers

A = 0
N = 0

for i in range(len(communes)):
    if communes[i][1] == 'Auxerre':
        A = communes[i][0]

    if communes[i][1] == 'Nevers':
        N = communes[i][0]


# Regroupement des populations des deux villes

C = [[A, 'Auxerre'], [N, 'Nevers']]

for i in range(len(C)):
    c = C[i][0]

    for j in range(len(communes_2008)):
        if communes_2008[j][0] == c:
            C[i] = C[i] + [communes_2008[j][1]]

    for j in range(len(communes_2016)):
        if communes_2016[j][0] == c:
            C[i] = C[i] + [communes_2016[j][1]]

    for j in range(len(communes_2021)):
        if communes_2021[j][0] == c:
            C[i] = C[i] + [communes_2021[j][1]]

    for j in range(len(communes_2023)):
        if communes_2023[j][0] == c:
            C[i] = C[i] + [communes_2023[j][1]]


# Recuperation des populations

dates = [2008, 2016, 2021, 2023]

A_pop = C[0][2:]
N_pop = C[1][2:]

print("Code INSEE Auxerre :", A)
print("Code INSEE Nevers :", N)

print("Population d'Auxerre :", A_pop)
print("Population de Nevers :", N_pop)


# Representation graphique

from matplotlib import pyplot as plt

plt.plot(dates, A_pop, color='b', label='Auxerre')
plt.plot(dates, N_pop, color='r', label='Nevers')

plt.scatter(dates, A_pop, color='b')
plt.scatter(dates, N_pop, color='r')

plt.title("Evolution de la population d'Auxerre et de Nevers")
plt.ylabel('Population')
plt.xlabel('Annees')
plt.legend()
plt.show()
