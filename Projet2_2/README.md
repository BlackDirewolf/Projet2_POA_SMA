# Contract Net : qui livre le colis ? (HAI716I, projet 2, partie 2, sujet A)

Simulation en Python d'un Contract Net sur une grille : un manager attribue des livraisons à des robots par appel d'offres (robots honnêtes puis stratégiques), puis le protocole est modifié (prix fixe, pannes). La graine aléatoire est fixée, donc les résultats sont reproductibles.

## Lancer les simulations

Chaque lancement affiche les positions des robots et les mesures, et écrit la trace de tous les messages dans `<nom_trace>.txt` :

Simulation 1 :
    python part1.py <nom_trace>

Simulation 1.4 :
    python part1_4.py <nom_trace>

Simulation 3 :
    python part2.py <nom_trace>

La graine est la constante `DEFAULT_SEED` 



## Paramètres

- grille : 15 x 15 (`HEIGHT`, `WIDTH` dans `main.py`), position = `[ligne, colonne]`
- 6 robots (`NB_ROBOTS`), 30 livraisons (`NB_DELIVERIES`)
- distance maximale acceptée par un robot (`DIST_MAX`) : [À COMPLÉTER : valeur], identique pour tous les robots
- stratégies d'offre : `honesty` (coût réel), `greedy` (coût x 1,3), `optimistic` (coût x 0,7), `changing` (x 1,3 si coût <= 10, x 1,2 si coût <= 13, sinon coût réel) ; offres arrondies
- prix fixe : 15 par livraison
- pannes : probabilité 10 % à chaque tentative de livraison

## Contenu

- `main.py` : paramètres, création de la grille, des robots et des livraisons, lancement et mesures
- `manager.py` : le manager, les quatre temps du Contract Net, la trace des messages, la réattribution après une panne
- `robot.py` : le robot, le calcul du coût, les stratégies d'offre, la livraison
- journal de bord : `journal_de_bord.pdf`