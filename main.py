import random

from models import Machine
from simulator import propager, isoler_machine, restaurer_machine
from scenarios import creer_scenario1, creer_scenario2
from logger import ajouter_evenement, afficher_journal, exporter_journal
from results import compter_infectees, verifier_service


def creer_machines(scenario):
    machines = {}

    for nom in scenario["machines"]:
        machines[nom] = Machine(nom)

    machine_depart = scenario["infectee_depart"]
    machines[machine_depart].etat = "INFECTE"

    return machines


def simulation_decision(scenario, machine_a_isoler):
    machines = creer_machines(scenario)
    journal = []

    machine_depart = scenario["infectee_depart"]

    ajouter_evenement(
        journal,
        machine_depart + " est infectée au départ"
    )

    isoler_machine(
        machines[machine_a_isoler],
        journal
    )

    for destination in scenario["connexions"][machine_depart]:
        propager(
            machines[machine_depart],
            machines[destination],
            journal
        )

    nombre_infectees = compter_infectees(
        list(machines.values())
    )

    service = verifier_service(
        machines[scenario["service_prioritaire"]]
    )

    return machines, journal, nombre_infectees, service


def rejouer_scenario(scenario, machine_a_isoler):

    random.seed(scenario["seed"])

    print(
        "\nReplay du scénario avec la graine :",
        scenario["seed"]
    )

    return simulation_decision(
        scenario,
        machine_a_isoler
    )


def afficher_menu():
    print("\n=== VIRUS ZÉRO ===")
    print("1 - Isoler une machine")
    print("2 - Restaurer une machine")
    print("3 - Lancer une simulation")
    print("4 - Quitter")


def main():

    scenario = creer_scenario1()

    machines = creer_machines(scenario)

    journal = []

    afficher_menu()

    choix = input("Votre choix : ")

    # ==============================
    # 1 - ISOLER
    # ==============================

    if choix == "1":

        print("\n=== ISOLATION ===")

        machine = input(
            "Nom de la machine à isoler (A, B ou C) : "
        ).upper()

        if machine in machines:

            isoler_machine(
                machines[machine],
                journal
            )

            print(machines[machine])

            afficher_journal(journal)

        else:
            print("Machine inconnue.")

    # ==============================
    # 2 - RESTAURER
    # ==============================

    elif choix == "2":

        print("\n=== RESTAURATION ===")

        machine = input(
            "Nom de la machine à restaurer (A, B ou C) : "
        ).upper()

        if machine in machines:

            restaurer_machine(
                machines[machine],
                journal
            )

            print(machines[machine])

            afficher_journal(journal)

        else:
            print("Machine inconnue.")

    # ==============================
    # 3 - SIMULATION
    # ==============================

    elif choix == "3":

        print("\n=== GRAINE DU SCÉNARIO ===")
        print("Seed :", scenario["seed"])

        machine_depart = scenario["infectee_depart"]

        ajouter_evenement(
            journal,
            machine_depart + " est infectée au départ"
        )

        # A -> B
        propager(
            machines["A"],
            machines["B"],
            journal
        )

        # Isolation de B
        isoler_machine(
            machines["B"],
            journal
        )

        # B -> C
        propager(
            machines["B"],
            machines["C"],
            journal
        )

        liste_machines = list(machines.values())

        nombre_infectees = compter_infectees(
            liste_machines
        )

        service = verifier_service(
            machines[scenario["service_prioritaire"]]
        )

        print("\n=== RÉSULTATS ===")

        for machine in liste_machines:
            print(machine)

        print(
            "\nPostes touchés :",
            nombre_infectees
        )

        print(
            "Service prioritaire :",
            service
        )

        afficher_journal(journal)

        exporter_journal(
            journal,
            "logs/simulation.log"
        )

        print(
            "\nJournal exporté dans logs/simulation.log"
        )

        # =========================================
        # COMPARAISON DES DÉCISIONS
        # =========================================

        print("\n=== COMPARAISON DES DÉCISIONS ===")

        print(
            "Même graine utilisée pour les deux décisions :",
            scenario["seed"]
        )

        # =========================================
        # DÉCISION 1 : ISOLER B
        # =========================================

        machines_b, journal_b, infectees_b, service_b = rejouer_scenario(
            scenario,
            "B"
        )

        print("\n--- Décision 1 : isoler B ---")

        print(
            "Postes touchés :",
            infectees_b
        )

        print(
            "Service :"
            service_b
        )

        afficher_journal(journal_b)

        exporter_journal(
            journal_b,
            "logs/decision_B.log"
        )

        # =========================================
        # DÉCISION 2 : ISOLER A
        # =========================================

        machines_a, journal_a, infectees_a, service_a = rejouer_scenario(
            scenario,
            "A"
        )

        print("\n--- Décision 2 : isoler A ---")

        print(
            "Postes touchés :",
            infectees_a
        )

        print(
            "Service :",
            service_a
        )

        afficher_journal(journal_a)

        exporter_journal(
            journal_a,
            "logs/decision_A.log"
        )

        # =========================================
        # DÉCISION RECOMMANDÉE
        # =========================================

        print("\n=== DÉCISION RECOMMANDÉE ===")

        if service_a == "DISPONIBLE" and service_b == "INDISPONIBLE":

            print("Il est préférable d'isoler A.")

            print(
                "Postes touchés :",
                infectees_a
            )

            print(
                "Service prioritaire :",
                service_a
            )

        else:

            print("Aucune décision clairement meilleure.")

        # =========================================
        # DEUXIÈME SCÉNARIO
        # =========================================

        print("\n=== DEUXIÈME SCÉNARIO ===")

        scenario2 = creer_scenario2()

        machines2, journal2, infectees2, service2 = simulation_decision(
            scenario2,
            "B"
        )

        print("\n--- Scénario 2 : isoler B ---")

        print(
            "Postes touchés :",
            infectees2
        )

        print(
            "Service :",
            service2
        )

        for machine in machines2.values():
            print(machine)

        afficher_journal(journal2)

        exporter_journal(
            journal2,
            "logs/scenario2.log"
        )

        print(
            "\nJournal du scénario 2 exporté dans logs/scenario2.log"
        )

    # ==============================
    # 4 - QUITTER
    # ==============================

    elif choix == "4":

        print("Au revoir !")

    else:

        print("Choix invalide.")


if __name__ == "__main__":
    main()