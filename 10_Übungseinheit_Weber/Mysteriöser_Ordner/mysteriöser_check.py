try:
    with open("anleitung.txt", "r"):
        print("Perfekt! Sie haben Python im richtigen Ordner gestartet")
except FileNotFoundError:
    print("Nicht ganz! Sie haben Python im falschen Ordner gestartet. Starten Sie Python aus dem Skriptordner!")