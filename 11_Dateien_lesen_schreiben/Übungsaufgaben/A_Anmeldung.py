"""
02.12.26
╔══════════════════════════════════════╗
║     DATEIEN LESEN UND SCHREIBEN      ║
╚══════════════════════════════════════╝
"""
# Lernsituation: Wir digitalisieren den Kaminkehrerlauf
#
# Die Anmeldung läuft mit unserem Programm. Nach jedem Neustart ist die Startliste leer.
# Unser Ziel: Die Startliste bleibt erhalten, wenn das Programm beendet wird.
# Die Datei startliste.txt liegt im selben Ordner wie dieses Programm.
#
# Aufgabe 3a:
#   Ersetzen Sie die Zeile  startliste = []  durch das Lesen der Datei startliste.txt.
#   Geben Sie die Liste danach aus.
#   Probe: Programm starten   →   ['Lena Huber\n', 'Mia Vogel\n']

# ---------- Lücke 1: Datei lesen
startliste = []

# ---------- unsere Anmeldung (die gibt es schon)
name = input("Bitte Name eingeben: ")
while name != "ende":
    startliste.append(name)
    name = input("Bitte Name eingeben: ")

# Aufgabe 3b:
#   Schreiben Sie nach der Schleife alle Läufer der Liste in die Datei startliste.txt.
#   Probe: Sepp Niedermeyer anmelden, ende eingeben, Programm neu starten
#          →   ['Lena Huber\n', 'Mia Vogel\n', 'Sepp Niedermeyer\n']

# ---------- Lücke 2: Datei schreiben




# ──────────────────────────────────────────────────────────────────────
# TIPPS – erst lesen, wenn Sie nicht weiterkommen!
# - 3a: Drei Schritte wie auf dem Infoblatt, Karte 3: öffnen mit "r", lesen mit readlines(), schließen.
# - 3a: Das Ergebnis von readlines() ist schon die Liste: startliste = datei.readlines()
# - 3b: Öffnen mit "w", dann eine for-Schleife über die Liste, danach schließen.
# - FileNotFoundError: Die Konsole muss in dem Ordner stehen, in dem startliste.txt liegt.
