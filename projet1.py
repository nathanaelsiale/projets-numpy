import numpy as np

#création des données fictives
#soit une classe de 30 étudiants avec leurs notes

notes = np.random.randint(0,21,30)
print(notes)

#calcul de moyenne, minimum, maximun, somme
moyenne = np.mean(notes)
minimum = np.min(notes)
maximum = np.max(notes)
somme = np.sum(notes)

print("la note supérieure est",maximum,
      "\n la note inférieur est", minimum,
      "\n la somme des notes est", somme,
      "\n la moyenne des notes est", moyenne)

#calcul de statistique
median = np.median(notes)
variance = np.var(notes)
ecart_type = np.std(notes)

print("la mediane est",median,
      "\n la variance est", variance,
      "\n l'écart-type est", ecart_type)

#le tri des notes
notes_triees = np.sort(notes)
print(notes_triees)

excellents = notes[notes >= 16]
mediocres = notes[notes <= 5]
moyen = notes[notes == 10]

print("la note excéllents est",excellents,
      "\n la note médiocre est", mediocres,
      "\n la note moyenne est", moyen)

admis = notes[notes >= 10]
print("le nombre des admis :", len(admis))
print("le nombre d'étudiant excéllent", len(excellents))

pourcentage_reuissite = (len(admis) / len(notes)) * 100
print("le pourcentage de reuissite est", pourcentage_reuissite,"%")

#la note la plus fréquente

valeurs, repetitions = np.unique(notes, return_counts=True)

index_max = np.argmax(repetitions)

note_plus_frequente = valeurs[index_max]
print(note_plus_frequente)








"""
vente_jour = np.random.randint(1000,10001,365)
print(vente_jour)

best_day = np.max(vente_jour)
lose_day = np.min(vente_jour)
mean_day = np.mean(vente_jour)
total = np.sum(vente_jour)

print(" jour meilleur",best_day,
      "\n mauvais jour", lose_day,
      "\n jour moyen", mean_day,
      "\n total annuel", total)

"""