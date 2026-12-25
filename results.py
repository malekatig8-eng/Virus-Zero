def compter_infectees(machines):
    compteur = 0

    for machine in machines:
        if machine.etat == "INFECTE" or machine.etat == "ISOLE":
            compteur += 1

    return compteur

def verifier_service(machine):
    if machine.etat == "ISOLE":
        return "INDISPONIBLE"

    return "DISPONIBLE"


def afficher_resultats(machines, service):
    nombre_infectees = compter_infectees(machines)

    print("\n=== RÉSULTATS ===")
    print("Machines infectées :", nombre_infectees)
    print("Service prioritaire :", service)