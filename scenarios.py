def creer_scenario1():
    scenario = {
        "nom": "Scenario 1",
        "seed": 1001,

        "machines": ["A", "B", "C"],

        "connexions": {
            "A": ["B"],
            "B": ["A", "C"],
            "C": ["B"]
        },

        "infectee_depart": "A",

        "service_prioritaire": "B"
    }

    return scenario
def creer_scenario2():
    scenario = {
        "nom": "Scenario 2",
        "seed": 2002,

        "machines": ["A", "B", "C"],

        "connexions": {
            "A": ["B", "C"],
            "B": ["A"],
            "C": ["A"]
        },

        "infectee_depart": "A",

        "service_prioritaire": "B"
    }

    return scenario