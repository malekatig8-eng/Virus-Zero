from datetime import datetime


def ajouter_evenement(journal, message):
    heure = datetime.now().strftime("%H:%M:%S")

    evenement = f"[{heure}] {message}"

    journal.append(evenement)


def afficher_journal(journal):
    print("\n=== JOURNAL DES ÉVÉNEMENTS ===")

    for evenement in journal:
        print(evenement)


def exporter_journal(journal, fichier):
    with open(fichier, "w", encoding="utf-8") as f:
        for evenement in journal:
            f.write(evenement + "\n")