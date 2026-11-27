import json
import os

DATEI = "aufgaben.json"


def laden():
    """Liest die Aufgaben aus der Datei."""
    if not os.path.exists(DATEI):
        return []
    with open(DATEI, "r", encoding="utf-8") as f:
        return json.load(f)


def speichern(aufgaben):
    """Speichert die Aufgaben in der Datei."""
    with open(DATEI, "w", encoding="utf-8") as f:
        json.dump(aufgaben, f, ensure_ascii=False, indent=2)


def anzeigen(aufgaben):
    """Zeigt alle Aufgaben an."""
    if len(aufgaben) == 0:
        print("Keine Aufgaben vorhanden.")
        return
    for nummer, aufgabe in enumerate(aufgaben, start=1):
        if aufgabe["erledigt"]:
            haken = "x"
        else:
            haken = " "
        print(f"{nummer}. [{haken}] {aufgabe['titel']}")


def hinzufuegen(aufgaben):
    titel = input("Neue Aufgabe: ").strip()
    if titel == "":
        print("Der Text darf nicht leer sein.")
        return
    aufgaben.append({"titel": titel, "erledigt": False})
    print("Aufgabe hinzugefügt.")


def nummer_fragen(aufgaben, frage):
    """Fragt nach einer Nummer und prüft, ob sie gültig ist."""
    eingabe = input(frage)
    if not eingabe.isdigit():
        print("Bitte eine Zahl eingeben.")
        return None
    nummer = int(eingabe)
    if nummer < 1 or nummer > len(aufgaben):
        print("Diese Nummer gibt es nicht.")
        return None
    return nummer - 1


def erledigen(aufgaben):
    index = nummer_fragen(aufgaben, "Welche Aufgabe ist erledigt? Nummer: ")
    if index is not None:
        aufgaben[index]["erledigt"] = True
        print("Aufgabe als erledigt markiert.")


def loeschen(aufgaben):
    index = nummer_fragen(aufgaben, "Welche Aufgabe löschen? Nummer: ")
    if index is not None:
        aufgaben.pop(index)
        print("Aufgabe gelöscht.")


def main():
    aufgaben = laden()

    while True:
        print()
        print("=== To-Do-Liste ===")
        print("1 - Aufgaben anzeigen")
        print("2 - Aufgabe hinzufügen")
        print("3 - Aufgabe erledigen")
        print("4 - Aufgabe löschen")
        print("0 - Beenden")
        wahl = input("Auswahl: ").strip()
        print()

        if wahl == "1":
            anzeigen(aufgaben)
        elif wahl == "2":
            hinzufuegen(aufgaben)
        elif wahl == "3":
            erledigen(aufgaben)
        elif wahl == "4":
            loeschen(aufgaben)
        elif wahl == "0":
            speichern(aufgaben)
            print("Tschüss!")
            break
        else:
            print("Ungültige Auswahl.")

        speichern(aufgaben)


main()
