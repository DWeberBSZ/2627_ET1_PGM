'''
Übungsaufgabe: Durchschnitt einer Liste
========================================

Arbeitsauftrag:
    - Berechnen Sie das arithmetische Mittel aller Elemente in folgender Liste: [8, 23, 19, 57, 70, 3]
    - Verzichten Sie zunächst auf die Verwendung der Python sum-Funktion. 
    - Geben Sie das Ergebnis auf der Konsole aus.

ZUSATZAUFGABE: Führen Sie die Berechnung anschließend mit der Python sum-Funktion durch.

Zeit: 15 Minuten, Einzelarbeit
'''

meine_liste = [8, -30, 19, 645, 70, 213]
summe = 0 # Hier landet die Summe drin


# Teilaufgabe: Summe berechnen

# Notiz: Die range-Funktion liefert als Rückgabewert eine Liste (Sequenz) von ... bis ....

for i in range(0, len(meine_liste)): # 0, 1, 2, 3, 4, 5
    # Berechnung der Summe????
    summe = summe + meine_liste[i]

summe = 0
# Das geht sogar noch einfacher!
for wert in meine_liste: # Die Werte der Liste landen direkt in wert!
    summe = summe + wert

print(summe)

# Teilaufgabe: Durch Anzahl der Elemente teilen
# durchschnitt = summe / len(meine_liste)
durchschnitt = sum(meine_liste) / len(meine_liste) # keine Schleife notwendig!
print(durchschnitt)

# RECHERCHE: Wie funktioniert die Summenberechnung einfacher mit der sum()-Funktion?
