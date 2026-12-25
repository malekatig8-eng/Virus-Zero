# Virus Zéro

## 1. Présentation

**Virus Zéro** est un simulateur d'incident viral sur un réseau informatique fictif.

Le programme permet de simuler la propagation d'une infection entre plusieurs machines, d'isoler ou de restaurer une machine, puis de comparer différentes décisions de confinement.

Le projet a été réalisé dans le cadre du mini-projet de sécurité informatique **P2 — Virus Zéro**.

## 2. Fonctionnalités

Le programme permet de :

- représenter un réseau de machines fictives ;
- définir une machine initialement infectée ;
- simuler la propagation de l'infection ;
- isoler une machine ;
- restaurer une machine ;
- enregistrer les événements avec leur heure ;
- utiliser une graine (`seed`) pour rejouer un scénario ;
- comparer plusieurs décisions de confinement ;
- mesurer le nombre de postes touchés ;
- vérifier la disponibilité du service prioritaire ;
- exporter les journaux dans des fichiers `.log`.

## 3. Organisation du code

```text
Projet_securité/
│
├── main.py
├── models.py
├── simulator.py
├── scenarios.py
├── logger.py
├── results.py
│
├── scenarios/
│   ├── scenario1.json
│   └── scenario2.json
│
└── logs/
    ├── simulation.log
    ├── decision_A.log
    ├── decision_B.log
    └── scenario2.log
```

### Rôle des fichiers

- `main.py` : programme principal et menu utilisateur.
- `models.py` : définition de la classe `Machine`.
- `simulator.py` : propagation, isolation et restauration.
- `scenarios.py` : définition des scénarios et de leurs seeds.
- `logger.py` : création, affichage et export des journaux.
- `results.py` : calcul des postes touchés et vérification du service.
- `scenarios/` : fichiers décrivant les scénarios.
- `logs/` : journaux générés par les simulations.

## 4. Installation

Le projet utilise Python 3.

Aucune bibliothèque externe n'est nécessaire.

Vérifier l'installation de Python :

```bash
python --version
```

## 5. Lancement

Depuis le dossier du projet :

```bash
python main.py
```

Le menu principal est :

```text
=== VIRUS ZÉRO ===
1 - Isoler une machine
2 - Restaurer une machine
3 - Lancer une simulation
4 - Quitter
```

## 6. Exemple de test

Le scénario principal utilise le graphe :

```text
A — B — C
```

avec :

- `A` infectée au départ ;
- `B` portant le service prioritaire ;
- seed du scénario : `1001`.

Deux décisions sont comparées.

### Décision 1 : isoler B

B est isolée après avoir été atteinte.

Résultat :

```text
Postes touchés : 2
Service : INDISPONIBLE
```

### Décision 2 : isoler A

A est isolée avant la propagation vers B.

Résultat :

```text
Postes touchés : 1
Service : DISPONIBLE
```

La décision recommandée est donc :

```text
Il est préférable d'isoler A.
```

Le journal permet de justifier cette décision :

```text
A est infectée au départ
A a été isolée
A n'a pas infecté B car la machine est isolée
```

## 7. Replay

Les scénarios possèdent une graine permettant de rejouer le même scénario.

Pour le scénario principal :

```text
Seed : 1001
```

Les deux décisions sont rejouées avec cette même graine afin de pouvoir les comparer dans les mêmes conditions.

## 8. Journaux

Les événements sont enregistrés avec leur heure.

Exemple :

```text
[15:39:57] A est infectée au départ
[15:39:57] A a infecté B
[15:39:57] B a été isolée
[15:39:57] B n'a pas infecté C car la machine est isolée
```

Les journaux sont exportés dans le dossier `logs/`.

## 9. Deuxième scénario

Un deuxième scénario est également disponible afin de tester une autre topologie du réseau et une autre situation de propagation.

Sa seed est :

```text
2002
```