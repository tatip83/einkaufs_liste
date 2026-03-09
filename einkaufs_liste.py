print("Einkaufsliste: ")

print("Wähle aus: einfügen, löschen, anzeigen oder beenden")
einkaufs_liste = []
while True:
    eingabe = input("Eingabe: ")
    if eingabe == "einfügen":
        artikel = input("Artikel: ")
        einkaufs_liste.append(artikel)
    elif eingabe == "löschen":
        artikel = input("Artikel: ")
        if artikel in einkaufs_liste:
            einkaufs_liste.remove(artikel)
        else:
            print("Artikel nicht in der Liste.")
    elif eingabe == "anzeigen":
        print("Einkaufsliste:")
        for artikel in einkaufs_liste:
            print("- " + artikel)
    elif eingabe == "beenden":
        break
    else:
        print("Ungültige Eingabe. Bitte versuche es erneut.")

    