from logger import ajouter_evenement


def propager(source, destination, journal):
    if source.etat == "INFECTE" and destination.etat == "SAIN":
        destination.etat = "INFECTE"

        ajouter_evenement(
            journal,
            source.nom + " a infecté " + destination.nom
        )

        return True

    if source.etat == "ISOLE":
        ajouter_evenement(
            journal,
            source.nom + " n'a pas infecté "
            + destination.nom
            + " car la machine est isolée"
        )

    return False


def isoler_machine(machine, journal):
    machine.etat = "ISOLE"

    ajouter_evenement(
        journal,
        machine.nom + " a été isolée"
    )


def restaurer_machine(machine, journal):
    machine.etat = "SAIN"

    ajouter_evenement(
        journal,
        machine.nom + " a été restaurée"
    )