#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generateur du "Book Python pour Comptables" (style Jedha) - VERSION COURS MAGISTRAL.
Chaque notebook est un veritable chapitre : theorie developpee, explications
conceptuelles, "pourquoi" avant le "comment", et code en appui.
Les notebooks sont auto-portants (ils generent leurs propres donnees).
"""
import nbformat as nbf
import os

OUT_DIR = os.path.join(os.path.dirname(__file__), "notebooks")
os.makedirs(OUT_DIR, exist_ok=True)

def md(text):
    return nbf.v4.new_markdown_cell(text.strip("\n"))

def code(text):
    return nbf.v4.new_code_cell(text.strip("\n"))

def build(filename, title, cells):
    nb = nbf.v4.new_notebook()
    nb["cells"] = cells
    nb["metadata"] = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.x"},
        "title": title,
    }
    with open(os.path.join(OUT_DIR, filename), "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print("OK ->", filename, "(", len(cells), "cellules )")

def header(num, titre, duree, objectifs, prerequis):
    obj = "\n".join([f"- {o}" for o in objectifs])
    return md(f"""
# 📘 Module {num} — {titre}

> **Book Python pour Comptables** · cours magistral · boite a outils mission
> ⏱️ Duree indicative : {duree}

---

## 🎯 Ce que vous saurez faire a la fin de ce module
{obj}

## 🧰 Prerequis
{prerequis}

## 📖 Comment lire ce chapitre
Ce notebook est concu comme un **cours**. Les cellules de texte developpent la
**theorie** et le **raisonnement** ; les cellules de code sont la pour
**experimenter** ce que le texte vient d'expliquer. Lisez d'abord, executez
ensuite (`Maj + Entree`), puis **modifiez le code** pour verifier votre comprehension.

> 💡 *Conseil pedagogique* : ne vous contentez pas d'executer. A chaque cellule de
> code, demandez-vous « qu'est-ce que j'attends comme resultat ? » avant de lancer.
> L'ecart entre ce que vous attendiez et ce qui sort est exactement la ou vous apprenez.

---
""")

FEC_GENERATOR = r'''
# === Generation d'un FEC (Fichier des Ecritures Comptables) synthetique ===
# Aucune donnee reelle : tout est genere aleatoirement mais de facon realiste.
# Le FEC est le format legal (art. A.47 A-1 du LPF) que toute entreprise doit
# pouvoir produire en cas de controle. Le simuler permet de s'entrainer sans
# manipuler de donnees confidentielles.
import numpy as np
import pandas as pd

np.random.seed(42)  # graine fixe => resultats reproductibles d'une execution a l'autre

def generer_fec(n_ecritures=1200, annee=2025):
    """Genere un journal d'ecritures comptables equilibre (debit = credit)."""
    comptes = {
        "401000": "Fournisseurs",
        "411000": "Clients",
        "512000": "Banque",
        "606300": "Fournitures entretien",
        "606400": "Fournitures administratives",
        "613200": "Locations immobilieres",
        "615000": "Entretien et reparations",
        "622600": "Honoraires",
        "626000": "Frais postaux et telecom",
        "707000": "Ventes de marchandises",
        "445660": "TVA deductible",
        "445710": "TVA collectee",
        "445510": "TVA a decaisser",
        "641000": "Salaires",
        "421000": "Personnel - remunerations dues",
    }
    journaux = ["AC", "VE", "BQ", "OD"]  # Achats, Ventes, Banque, Operations diverses
    lignes = []
    num_piece = 0
    for _ in range(n_ecritures):
        num_piece += 1
        jrnl = np.random.choice(journaux, p=[0.4, 0.35, 0.15, 0.10])
        jour = np.random.randint(1, 28)
        mois = np.random.randint(1, 13)
        date = pd.Timestamp(year=annee, month=mois, day=jour)
        ref = f"{jrnl}{annee}{num_piece:05d}"
        ht = round(np.random.gamma(2.0, 350), 2)
        taux = np.random.choice([0.20, 0.10, 0.055], p=[0.8, 0.15, 0.05])
        tva = round(ht * taux, 2)
        ttc = round(ht + tva, 2)
        if jrnl == "AC":
            lignes += [
                (ref, date, jrnl, np.random.choice(["606300","606400","615000","622600","626000"]), ht, 0),
                (ref, date, jrnl, "445660", tva, 0),
                (ref, date, jrnl, "401000", 0, ttc),
            ]
        elif jrnl == "VE":
            lignes += [
                (ref, date, jrnl, "411000", ttc, 0),
                (ref, date, jrnl, "707000", 0, ht),
                (ref, date, jrnl, "445710", 0, tva),
            ]
        elif jrnl == "BQ":
            if np.random.rand() < 0.5:
                lignes += [(ref, date, jrnl, "512000", ttc, 0), (ref, date, jrnl, "411000", 0, ttc)]
            else:
                lignes += [(ref, date, jrnl, "401000", ttc, 0), (ref, date, jrnl, "512000", 0, ttc)]
        else:
            brut = round(np.random.gamma(3, 900), 2)
            lignes += [(ref, date, jrnl, "641000", brut, 0), (ref, date, jrnl, "421000", 0, brut)]

    fec = pd.DataFrame(lignes, columns=["EcritureNum","EcritureDate","JournalCode","CompteNum","Debit","Credit"])
    fec["CompteLib"] = fec["CompteNum"].map(comptes)
    fec = fec.sort_values("EcritureDate").reset_index(drop=True)
    return fec

fec = generer_fec()
print("FEC genere :", fec.shape[0], "lignes")
fec.head(8)
'''

def exercice(enonce, correction):
    return md(f"""
## 🧪 Exercice d'application

{enonce}

<details>
<summary>💡 Voir la correction</summary>

```python
{correction}
```
</details>
""")

def a_retenir(points):
    p = "\n".join([f"- {x}" for x in points])
    return md(f"""
---
## 🧠 A retenir

{p}
""")

# ===========================================================================
# MODULE 00 — Prise en main
# ===========================================================================
build("00_prise_en_main.ipynb", "Prise en main", [
    header("00", "Prise en main : l'environnement de travail du data-comptable", "30 min",
        ["Expliquer ce qu'est un notebook et pourquoi c'est l'outil ideal en mission",
         "Distinguer cellule de texte et cellule de code, et les executer",
         "Comprendre le role d'un interpreteur Python et d'une librairie",
         "Ecrire et lancer son premier calcul comptable"],
        "Aucun. Ce module part de zero cote outils. Une simple curiosite suffit."),
    md("""
## 1. Pourquoi un comptable devrait-il coder ?

Posons le decor. Vous maitrisez deja un outil de calcul puissant : le **tableur**.
Excel vous accompagne depuis des annees, et il est excellent. Mais il atteint
ses limites des que :

- le volume depasse quelques centaines de milliers de lignes (un FEC de groupe peut
  en compter plusieurs millions) ;
- vous devez **rejouer exactement le meme controle** chaque mois, sans risque d'erreur
  de manipulation (une cellule ecrasee, un filtre oublie) ;
- vous voulez **tracer** et **auditer** votre raisonnement : qui a fait quoi, avec
  quelle formule, sur quelles donnees ;
- vous abordez des analyses que le tableur ne sait pas faire nativement
  (detection statistique d'anomalies, apprentissage automatique).

Python repond a ces quatre besoins. Ce n'est pas un remplacant d'Excel : c'est une
**extension de votre pouvoir d'analyse**. La logique comptable que vous possedez deja
(debit/credit, partie double, rapprochements, controles de coherence) reste la meme.
Vous allez simplement l'exprimer dans un langage qui ne fatigue jamais, ne se trompe
pas dans un copier-coller, et garde la memoire exacte de chaque etape.

> 📌 **Idee directrice du book** : vous n'apprenez pas « l'informatique ». Vous apprenez
> a **automatiser votre metier**. Chaque notion technique sera introduite par un besoin
> comptable concret.
"""),
    md("""
## 2. Qu'est-ce qu'un notebook, conceptuellement ?

Un **notebook** (fichier `.ipynb`, pour *Interactive PYthon NoteBook*) est un document
hybride. Imaginez un classeur dans lequel cohabitent deux natures de pages :

1. des **pages de texte** (cellules *Markdown*) : vos explications, vos hypotheses,
   vos commentaires de revue — exactement comme une note de travail ;
2. des **pages de calcul vivant** (cellules *code*) : du Python que l'ordinateur
   **execute** et dont il affiche le resultat juste en dessous.

Cette cohabitation est la raison pour laquelle le notebook s'est impose en finance et
en audit : il reunit dans **un seul fichier** la *demonstration* (le texte) et la
*preuve* (le calcul reproductible). C'est le dossier de travail ideal — celui qui,
ouvert six mois plus tard, se relit et se rejoue a l'identique.

### Le cycle d'execution
Quand vous selectionnez une cellule de code et appuyez sur `Maj + Entree` :
- le code part vers un programme appele **noyau** (*kernel*), un interpreteur Python
  qui tourne en arriere-plan ;
- le noyau execute les instructions, **garde en memoire** les variables creees ;
- le resultat s'affiche sous la cellule.

Point crucial : le noyau a une **memoire**. Une variable definie dans la cellule 3
reste disponible dans la cellule 10. L'**ordre d'execution** compte donc autant que
l'ordre d'affichage. C'est la premiere source de confusion des debutants : si vous
executez les cellules dans le desordre, vous pouvez obtenir des resultats incoherents.
La regle d'or : **executez de haut en bas**.
"""),
    md("""
## 3. Ou faire tourner tout cela : Google Colab

Pour executer un notebook, il faut un noyau Python. Vous pourriez l'installer sur
votre machine, mais le chemin le plus simple est **Google Colab** : un environnement
gratuit, heberge par Google, ou tout est deja pret. Aucune installation, vos notebooks
vivent sur votre **Google Drive**.

**Marche a suivre :**
1. Deposez les fichiers `.ipynb` de ce book dans un dossier de votre Drive.
2. Double-cliquez un notebook → *Ouvrir avec* → *Google Colaboratory*.
3. Executez la premiere cellule de code ci-dessous.

> ℹ️ *Pourquoi « auto-portant » ?* Chaque notebook de ce book **fabrique lui-meme**
> ses donnees d'exemple (un FEC simule). Vous n'avez donc aucun fichier a fournir
> pour vous entrainer, et vous ne manipulez jamais de donnees client confidentielles.
"""),
    md("""
## 4. Votre premiere cellule de code

Commencons par ce que tout comptable fait dix fois par jour : passer d'un montant
**HT** a un montant **TTC**. Lisez le code : chaque ligne est commentee. Le symbole
`#` introduit un **commentaire** — du texte ignore par Python, destine a l'humain.
"""),
    code("""
# --- Mon premier calcul en Python ---
ht = 1000              # on STOCKE 1000 dans une "variable" nommee ht
taux_tva = 0.20        # 20 % ecrit sous forme decimale (20/100)
tva = ht * taux_tva    # l'asterisque * est la multiplication
ttc = ht + tva         # le plus + est l'addition

# print() AFFICHE un resultat. Le f"..." permet d'inserer des variables entre {}
print(f"Montant HT  : {ht} EUR")
print(f"TVA a 20%   : {tva} EUR")
print(f"Montant TTC : {ttc} EUR")
"""),
    md("""
**Décortiquons ce qui vient de se passer**, car tout le reste en découle :

- `ht = 1000` : le signe `=` n'est pas l'égalité mathématique, c'est une **affectation**.
  On lit « la variable `ht` reçoit la valeur 1000 ». Une variable est une étiquette
  posée sur une valeur en mémoire.
- `ht * taux_tva` : Python calcule l'opération et **renvoie** un résultat, qu'on
  range aussitôt dans `tva`.
- `print(...)` : sans cette instruction, Python calcule mais **n'affiche rien**.
  C'est votre moyen de « voir » ce qui se passe.
- les `f"..."` (*f-strings*) : une chaîne de texte dans laquelle tout ce qui est entre
  accolades `{}` est remplacé par la valeur de la variable. Indispensable pour produire
  des messages lisibles.

> 🔧 **Expérimentez maintenant** : revenez dans la cellule, changez `ht = 1000` en
> `ht = 2500`, ré-exécutez. Tout se recalcule. C'est là toute la différence avec une
> valeur figée : vous décrivez *une logique*, pas *un résultat*.
"""),
    md("""
## 5. Les librairies : la boîte à outils de Python

Python « de base » sait faire des opérations simples. Sa véritable puissance vient des
**librairies** : des collections d'outils spécialisés, écrites par d'autres, que l'on
charge à la demande avec le mot-clé `import`. C'est l'équivalent de brancher un module
expert sur votre logiciel.

| Librairie | Rôle dans ce book |
|-----------|-------------------|
| `numpy`   | calcul numérique rapide (amortissements, taux, matrices) |
| `pandas`  | manipuler des tableaux de données (FEC, balance, grand livre) |
| `matplotlib` / `seaborn` | produire des graphiques |
| `scikit-learn` | machine learning (classification, clustering, anomalies) |

Sur Colab, ces librairies sont **déjà installées**. La cellule suivante les rend
disponibles et affiche leur version (un réflexe de traçabilité : savoir avec quelle
version on a travaillé).
"""),
    code("""
import numpy as np          # convention universelle : numpy => np
import pandas as pd         # convention universelle : pandas => pd

print("numpy  version :", np.__version__)
print("pandas version :", pd.__version__)
print("\\nEnvironnement pret. Vous pouvez passer au module 01.")
"""),
    md("""
**Pourquoi `import numpy as np` ?** Le `as np` crée un **alias** : au lieu d'écrire
`numpy.quelquechose` à chaque appel, on écrit `np.quelquechose`. Ce n'est pas obligatoire,
mais c'est une convention si répandue que tout le monde l'utilise. Respectez-la : votre
code sera immédiatement lisible par n'importe quel collègue ou tutoriel.
"""),
    a_retenir([
        "Un **notebook** réunit texte (Markdown) et code exécutable dans un seul document — le dossier de travail idéal car reproductible.",
        "`Maj + Entrée` exécute une cellule ; le **noyau** garde les variables en mémoire, donc **exécutez de haut en bas**.",
        "`=` est une **affectation** (« reçoit »), pas une égalité.",
        "`print()` affiche ; sans lui, Python calcule en silence.",
        "`import` charge une **librairie** ; `as` crée un alias (`np`, `pd`).",
        "**Colab** = environnement gratuit, vos notebooks vivent sur Google Drive.",
    ]),
    md("➡️ **Module suivant : les bases du langage Python, expliquées pour un comptable.**"),
])

# ===========================================================================
# MODULE 01 — Python essentiels pour comptables
# ===========================================================================
build("01_python_essentiels.ipynb", "Python essentiels", [
    header("01", "Python essentiels : la grammaire du langage", "1 h 30",
        ["Comprendre les types de donnees et pourquoi ils comptent en comptabilite",
         "Maitriser listes et dictionnaires (le plan de comptes en objet Python)",
         "Ecrire des conditions : la logique de tout controle comptable",
         "Ecrire des boucles : repeter un traitement sans effort",
         "Construire des fonctions : capitaliser ses controles en outils reutilisables",
         "Lire et ecrire un fichier"],
        "Module 00. Savoir executer une cellule."),
    md("""
## 1. Les types de données : la matière première

Avant de calculer, il faut comprendre **avec quoi** on calcule. En Python, toute valeur
possède un **type**, et ce type détermine ce que l'on a le droit de faire avec.
C'est exactement comme en comptabilité : on n'additionne pas un numéro de compte avec
un montant, même si les deux « ressemblent » à des nombres.

Les quatre types fondamentaux :

| Type | Nom Python | Exemple comptable |
|------|-----------|-------------------|
| Entier | `int` | une quantité, un exercice (2025) |
| Décimal | `float` | un montant (1250.50), un taux (0.20) |
| Texte | `str` | un libellé, un n° de compte, un SIREN |
| Booléen | `bool` | le résultat d'un contrôle (`True`/`False`) |

La distinction la plus importante pour vous est celle entre **nombre** et **texte**.
"""),
    code("""
compte = "606400"                       # str : ENTRE GUILLEMETS => c'est du texte
libelle = "Fournitures administratives" # str
montant_ht = 1250.50                    # float : un point decimal (pas de virgule !)
exercice = 2025                         # int : nombre entier, sans decimale
est_deductible = True                   # bool : vrai ou faux

# La fonction type() revele le type d'une valeur
print("compte        ->", type(compte))
print("montant_ht    ->", type(montant_ht))
print("exercice      ->", type(exercice))
print("est_deductible->", type(est_deductible))
"""),
    md("""
### ⚠️ Le piège des numéros de compte (à lire absolument)

Un numéro de compte, un SIREN, un code journal **ne sont PAS des nombres** : ce sont
des **identifiants**, qui se trouvent être écrits avec des chiffres. La preuve : on
n'additionne jamais deux numéros de compte. Et surtout, ils peuvent **commencer par un
zéro**.

Si vous stockez `"012345"` comme un nombre, Python (et Excel, et tout outil) considère
le zéro de tête comme insignifiant et l'efface : `012345` devient `12345`. En
comptabilité, c'est une **erreur grave** : le compte change d'identité.

**Règle absolue de ce book** : tout identifiant (compte, journal, tiers, SIREN) reste en
`str` (texte). Vous verrez plus loin qu'au chargement d'un fichier on le force
explicitement avec `dtype={"CompteNum": str}`.
"""),
    code("""
# Demonstration du piege
compte_texte = "012345"
compte_nombre = 12345
print("En texte  :", compte_texte, "(le zero est conserve)")
print("En nombre :", compte_nombre, "(le zero a disparu !)")

# Autre subtilite : deux types differents ne se melangent pas
print("\\nConcatenation de texte :", "Compte " + compte_texte)   # + colle deux textes
# print("Compte " + 12345)  # <-- decommentez : Python REFUSE (erreur de type). C'est voulu.
"""),
    md("""
## 2. Les conteneurs : listes et dictionnaires

Une variable simple ne tient qu'une valeur. Mais la comptabilité manipule des
**ensembles** : la liste des taux de TVA, le plan de comptes, les écritures d'un journal.
Python offre deux conteneurs essentiels.

### La liste `[ ]` — une suite ordonnée
Une **liste** range des éléments dans un ordre, chacun repérable par sa **position**
(appelée *index*). Point déroutant au début mais universel en informatique :
**on compte à partir de 0**. Le premier élément est à l'index `0`, le deuxième à `1`,
etc.
"""),
    code("""
taux_tva = [0.20, 0.10, 0.055, 0.021]   # liste des 4 taux de TVA francais

print("Toute la liste :", taux_tva)
print("Nombre de taux :", len(taux_tva))      # len() = longueur
print("1er element (index 0) :", taux_tva[0]) # taux normal
print("2e  element (index 1) :", taux_tva[1]) # taux intermediaire
print("Dernier element       :", taux_tva[-1])# l'index -1 = le dernier, astuce tres utile
"""),
    md("""
### Le dictionnaire `{ }` — des paires clé → valeur

Un **dictionnaire** associe à chaque **clé** une **valeur**. C'est la structure la plus
naturelle pour représenter un **plan de comptes** : la clé est le numéro, la valeur est
le libellé. On accède à une valeur non par sa position, mais par sa clé — comme on
consulte un compte par son numéro.
"""),
    code("""
plan_comptes = {
    "401000": "Fournisseurs",
    "411000": "Clients",
    "707000": "Ventes de marchandises",
    "445710": "TVA collectee",
    "606400": "Fournitures administratives",
}

# Acceder a une valeur par sa cle
print("Le compte 411000 est :", plan_comptes["411000"])

# Parcourir tout le plan
print("\\n--- Plan de comptes ---")
for numero, libelle in plan_comptes.items():   # .items() donne les paires (cle, valeur)
    print(f"  {numero} : {libelle}")
"""),
    md("""
## 3. Les conditions : la logique de tout contrôle

Tout contrôle comptable est une **condition** : *si* le montant dépasse un seuil,
*alors* il faut une validation ; *sinon* on laisse passer. Python exprime cela avec
`if` (si), `elif` (sinon si) et `else` (sinon).

La structure se lit littéralement comme une procédure de contrôle interne. L'**indentation**
(le décalage vers la droite, 4 espaces) n'est pas décorative : en Python, **c'est elle
qui délimite les blocs**. Ce qui est indenté sous le `if` ne s'exécute que si la condition
est vraie.
"""),
    code("""
def niveau_de_controle(montant):
    \"\"\"Determine le niveau de controle requis selon un seuil de signification.\"\"\"
    if montant >= 5000:
        return "Validation responsable comptable obligatoire"
    elif montant >= 1000:
        return "Controle standard (piece justificative)"
    else:
        return "Sous le seuil de signification"

# Testons sur plusieurs montants
for m in [250, 1500, 8000]:
    print(f"{m:>6} EUR -> {niveau_de_controle(m)}")
"""),
    md("""
Les **opérateurs de comparaison** disponibles : `==` (égal — attention, **double** signe
égal, car le simple `=` est réservé à l'affectation), `!=` (différent), `>`, `>=`, `<`,
`<=`. On combine plusieurs conditions avec `and` (et), `or` (ou), `not` (non) :
"""),
    code("""
montant = 1500
journal = "AC"

# Une ecriture d'achat de plus de 1000 EUR : double condition avec "and"
if montant > 1000 and journal == "AC":
    print("Achat significatif -> verifier le rapprochement bon de commande / facture")

# La comparaison renvoie un booleen (True/False)
print("Le montant depasse-t-il 1000 ?", montant > 1000)
"""),
    md("""
## 4. Les boucles : répéter sans se fatiguer

L'ordinateur ne se lasse jamais. Une **boucle `for`** applique le même traitement à
chaque élément d'un ensemble. C'est exactement ce qu'on veut pour contrôler *chaque*
écriture, *chaque* compte, *chaque* facture.
"""),
    code("""
factures = [1200, 450, 7800, 90, 3300]

# Calculer un total "a la main" pour comprendre la mecanique d'accumulation
total = 0                       # on part de zero
for f in factures:              # pour chaque facture f de la liste...
    total = total + f           # ...on l'ajoute au total (raccourci : total += f)
    print(f"  + {f:>5}  =>  cumul {total}")

print(f"\\nNombre de factures : {len(factures)}")
print(f"Total HT           : {total} EUR")
print(f"Facture moyenne    : {round(total/len(factures), 2)} EUR")
print(f"Facture maximale   : {max(factures)} EUR")  # max() et min() sont integres
"""),
    md("""
> 💡 **En pratique, vous bouclerez rarement à la main.** La librairie `pandas` (module 03)
> calcule un total ou une moyenne sur un million de lignes en une instruction. Mais
> comprendre la boucle est essentiel : c'est ce qui se passe « sous le capot », et il
> reste des cas où on en a besoin.
"""),
    md("""
## 5. Les fonctions : transformer un calcul en outil réutilisable

Voici le concept le plus important du module, et celui qui change une pratique. Une
**fonction** emballe une logique sous un nom, pour la **rejouer à volonté** sans la
réécrire. C'est le principe même de la *boîte à outils* : vous codez un contrôle **une
fois**, vous l'utilisez **partout**.

Anatomie d'une fonction :
- `def` ouvre la définition, suivi du **nom** ;
- entre parenthèses, les **paramètres** (les entrées) ;
- la chaîne entre `\"\"\"...\"\"\"` est la *docstring* : la documentation de l'outil ;
- `return` renvoie le résultat à l'appelant.

Construisons un mini-module TVA — le genre d'outil que vous réutiliserez dans toutes
vos missions.
"""),
    code("""
def calcul_ttc(ht, taux=0.20):
    \"\"\"A partir d'un HT et d'un taux, retourne (tva, ttc).

    taux=0.20 est une valeur PAR DEFAUT : si on ne precise pas le taux,
    Python utilise 20 %. On peut le surcharger pour le taux reduit.
    \"\"\"
    tva = round(ht * taux, 2)      # round(x, 2) arrondit a 2 decimales (les centimes)
    ttc = round(ht + tva, 2)
    return tva, ttc                # on renvoie DEUX valeurs d'un coup

def extraire_ht(ttc, taux=0.20):
    \"\"\"Operation inverse : retrouver le HT a partir du TTC.\"\"\"
    return round(ttc / (1 + taux), 2)

# Utilisation
tva, ttc = calcul_ttc(1000)             # taux par defaut (20 %)
print("HT 1000 au taux normal   -> TVA", tva, "| TTC", ttc)

tva_r, ttc_r = calcul_ttc(1000, 0.055)  # taux reduit precise
print("HT 1000 au taux 5,5%     -> TVA", tva_r, "| TTC", ttc_r)

print("TTC 1200 -> HT reconstitue :", extraire_ht(1200))
"""),
    md("""
Remarquez la puissance de la **valeur par défaut** `taux=0.20` : la fonction reste
simple dans le cas courant (`calcul_ttc(1000)`) tout en restant flexible
(`calcul_ttc(1000, 0.055)`). C'est une marque de bon outil : facile dans le cas
général, paramétrable dans les cas particuliers.
"""),
    md("""
## 6. Lire et écrire un fichier

Vos données vivent dans des fichiers. Comprenons la mécanique de base de la lecture/écriture
(pandas l'industrialisera ensuite). On fabrique un petit fichier CSV puis on le relit.
"""),
    code("""
# Ecriture : "w" = write (ecraser/creer). encoding="utf-8" gere les accents.
contenu = "compte;libelle;montant\\n606400;Fournitures;1250.50\\n707000;Ventes;9800.00\\n"
with open("extrait.csv", "w", encoding="utf-8") as f:
    f.write(contenu)
print("Fichier 'extrait.csv' ecrit.\\n")

# Lecture : "r" = read. Le bloc "with" ferme proprement le fichier a la fin.
with open("extrait.csv", "r", encoding="utf-8") as f:
    print(f.read())
"""),
    md("""
Le `with open(...) as f:` est la forme idiomatique : il **garantit la fermeture** du
fichier même en cas d'erreur. Le `\\n` dans le texte est un **retour à la ligne**.
On reviendra peu sur cette mécanique : en pratique vous écrirez `pd.read_csv("fichier.csv")`,
bien plus puissant. Mais savoir ce qui se passe dessous évite bien des incompréhensions.
"""),
    exercice(
        "Écrivez une fonction `tva_a_decaisser(collectee, deductible)` qui retourne la TVA "
        "nette due à l'État, arrondie au centime. Testez-la avec `collectee=4200` et "
        "`deductible=1850` (résultat attendu : 2350.0). Bonus : si le résultat est négatif, "
        "affichez « crédit de TVA reportable ».",
        "def tva_a_decaisser(collectee, deductible):\n"
        "    net = round(collectee - deductible, 2)\n"
        "    return net\n\n"
        "resultat = tva_a_decaisser(4200, 1850)\n"
        "print(resultat)  # 2350.0\n"
        "if resultat < 0:\n"
        "    print('Credit de TVA reportable :', -resultat)"),
    a_retenir([
        "Chaque valeur a un **type** ; ne jamais stocker un n° de compte/SIREN en nombre (le zéro de tête saute).",
        "**Liste** `[]` = suite ordonnée indexée à partir de 0 ; **dictionnaire** `{}` = paires clé→valeur (idéal pour un plan de comptes).",
        "`if/elif/else` exprime tout contrôle ; l'**indentation** délimite les blocs ; `==` compare, `=` affecte.",
        "La boucle `for` applique un traitement à chaque élément.",
        "Une **fonction** (`def ... return`) capitalise un contrôle en outil réutilisable, avec des paramètres par défaut.",
        "`with open(...)` lit/écrit un fichier proprement ; en pratique pandas prendra le relais.",
    ]),
    md("➡️ **Module suivant : NumPy, le moteur de calcul numérique.**"),
])

# ===========================================================================
# MODULE 02 — NumPy
# ===========================================================================
build("02_numpy.ipynb", "NumPy", [
    header("02", "NumPy : le calcul numerique applique a la finance", "1 h 15",
        ["Comprendre le tableau NumPy (array) et le principe de vectorisation",
         "Saisir pourquoi NumPy est le socle de pandas et du machine learning",
         "Construire un tableau d'amortissement lineaire puis degressif",
         "Pratiquer les calculs financiers : actualisation, VAN, annuites d'emprunt"],
        "Modules 00-01. Aisance avec variables, listes et fonctions."),
    md("""
## 1. Le problème que NumPy résout

Au module 01, pour additionner des factures, nous avons écrit une boucle. Cela
fonctionne, mais imaginez la même logique sur **deux millions de lignes**, avec en
plus des multiplications, des arrondis, des comparaisons. Une boucle Python pure
deviendrait lente, et le code, verbeux.

**NumPy** (*Numerical Python*) apporte une idée simple et révolutionnaire : le
**tableau homogène**, ou *array*. C'est une suite de nombres de **même type**, sur
laquelle on applique une opération **en une seule fois, à tous les éléments**. On
appelle cela la **vectorisation**.

L'analogie comptable : au lieu de saisir une formule cellule par cellule dans Excel,
vous l'écrivez **une fois** et elle s'applique à toute la colonne, instantanément.
NumPy fait cela, mais sans limite de taille et bien plus vite — parce que les calculs
sont délégués à du code optimisé écrit en langage C, sous le capot.

> 📌 **Pourquoi un comptable doit connaître NumPy alors qu'il manipulera surtout pandas ?**
> Parce que pandas **est construit sur NumPy**. Chaque colonne d'un tableau pandas est,
> au fond, un array NumPy. Comprendre NumPy, c'est comprendre la mécanique profonde de
> tout ce qui suit — y compris le machine learning, qui n'est que de l'algèbre sur des
> arrays.
"""),
    md("""
## 2. Array vs liste : la vectorisation en action

Comparons. Avec une **liste** Python, multiplier par 1,20 demande une boucle. Avec un
**array** NumPy, on écrit simplement `tableau * 1.20`.
"""),
    code("""
import numpy as np

# Une liste Python ordinaire
montants_liste = [1000, 2500, 800, 4200]
# montants_liste * 1.20  # <-- NE FAIT PAS ce qu'on croit (repeterait la liste). Essayez !

# Le meme en array NumPy
montants = np.array([1000, 2500, 800, 4200])
tva = montants * 0.20      # appliquee A TOUS les elements d'un coup : VECTORISATION
ttc = montants + tva

print("HT  :", montants)
print("TVA :", tva)
print("TTC :", ttc)
print("\\nTotal TTC :", ttc.sum(), "| Moyenne HT :", montants.mean(), "| Max :", montants.max())
"""),
    md("""
Une seule ligne, `montants * 0.20`, a calculé la TVA de tout le tableau. Et les méthodes
intégrées — `.sum()`, `.mean()`, `.max()`, `.std()` (écart-type) — donnent les
statistiques classiques sans effort. C'est cette **concision** et cette **vitesse** qui
font de NumPy le langage naturel du calcul financier.
"""),
    md("""
## 3. Cas concret : le tableau d'amortissement linéaire

Passons à un livrable que vous produisez régulièrement. Une immobilisation de
**30 000 €** amortie en **linéaire sur 5 ans**. En linéaire, la dotation annuelle est
constante : `valeur / durée`. Nous allons construire le tableau complet — dotation,
amortissement cumulé, valeur nette comptable (VNC) — en exploitant la vectorisation.

Deux fonctions NumPy clés ici :
- `np.arange(1, n+1)` génère la suite des années `[1, 2, ..., n]` ;
- `np.cumsum(...)` calcule la **somme cumulée** (le cumul progressif) — exactement la
  notion d'amortissement cumulé.
"""),
    code("""
import pandas as pd

valeur = 30000.0
duree = 5
annuite = valeur / duree                 # dotation annuelle constante = 6000

annees = np.arange(1, duree + 1)         # [1 2 3 4 5]
dotations = np.full(duree, annuite)      # [6000 6000 6000 6000 6000]
amort_cumule = np.cumsum(dotations)      # [6000 12000 18000 24000 30000]
vnc = valeur - amort_cumule              # valeur nette comptable, decroit jusqu'a 0

# On range le resultat dans un tableau pandas pour un affichage propre
tableau = pd.DataFrame({
    "Annee": annees,
    "Dotation": dotations,
    "Amort. cumule": amort_cumule,
    "VNC": vnc,
})
tableau.round(2)
"""),
    md("""
Lisez la dernière colonne : la VNC décroît régulièrement de 30 000 jusqu'à **0** en fin
de cinquième année. C'est la signature d'un amortissement linéaire correct. Vous venez
de produire, en quelques lignes reproductibles, ce qu'un tableur ferait avec des
formules recopiées et un risque d'erreur de recopie.
"""),
    md("""
## 4. L'amortissement dégressif

Le **dégressif** fiscal applique un taux constant à la VNC (et non à la valeur d'origine),
ce qui concentre la charge sur les premières années. Le taux dégressif = taux linéaire ×
coefficient fiscal (par ex. **1,75** pour une durée de 5 ans). Comme le calcul de chaque
année dépend de la VNC de l'année précédente, on a ici une **dépendance séquentielle** :
c'est l'un des cas où une boucle reste la façon la plus claire d'écrire le calcul.

> 🎓 *Leçon transversale* : vectoriser quand on peut, boucler quand il le faut. Un bon
> réflexe n'est pas « toujours vectoriser » mais « choisir l'outil adapté à la structure
> du calcul ». Ici, chaque ligne s'appuie sur la précédente → boucle.
"""),
    code("""
valeur = 30000.0
duree = 5
coef = 1.75
taux_degressif = (1 / duree) * coef      # 0.20 * 1.75 = 0.35

vnc = valeur
lignes = []
for an in range(1, duree + 1):
    # La derniere annee, on solde le reliquat pour atteindre exactement 0
    dotation = round(vnc * taux_degressif, 2) if an < duree else round(vnc, 2)
    vnc = round(vnc - dotation, 2)
    lignes.append((an, dotation, vnc))

pd.DataFrame(lignes, columns=["Annee", "Dotation degressive", "VNC"])
"""),
    md("""
Comparez avec le linéaire : la dotation de la 1re année (10 500 €) est bien supérieure à
6 000 €, puis elle décroît. Le dégressif est un **avantage de trésorerie** (charge
déductible plus tôt), sans changer le total amorti.
"""),
    md("""
## 5. La valeur temps de l'argent : actualisation et VAN

Concept financier fondamental : **1 000 € aujourd'hui valent plus que 1 000 € dans
trois ans**, car la somme d'aujourd'hui peut être placée. Pour comparer des flux qui
tombent à des dates différentes, on les ramène à aujourd'hui en les **actualisant** :
un flux `F` reçu dans `n` années vaut aujourd'hui `F / (1 + t)^n`, où `t` est le taux
d'actualisation.

La **Valeur Actuelle Nette (VAN)** d'un investissement est la somme de tous ses flux
actualisés. Règle de décision : **VAN > 0 → le projet crée de la valeur** à ce taux
d'exigence.
"""),
    code("""
taux_actu = 0.08
# Annee 0 = decaissement initial (negatif), puis flux annuels encaisses
flux = np.array([-50000, 12000, 15000, 18000, 20000, 22000])
periodes = np.arange(len(flux))           # [0 1 2 3 4 5]

# Vectorisation : chaque flux divise par (1+t)^periode, puis on somme
flux_actualises = flux / (1 + taux_actu) ** periodes
van = flux_actualises.sum()

print("Flux actualises :", np.round(flux_actualises, 0))
print(f"\\nVAN a 8% : {van:,.2f} EUR")
print("Decision :", "PROJET RENTABLE (VAN > 0)" if van > 0 else "A REJETER (VAN < 0)")
"""),
    md("""
Notez l'expression `flux / (1 + taux_actu) ** periodes` : c'est de la vectorisation pure.
`(1 + 0.08) ** [0,1,2,3,4,5]` produit le tableau des facteurs d'actualisation, et la
division s'applique terme à terme. Une formule financière entière tient sur une ligne,
lisible et juste.
"""),
    exercice(
        "Calculez l'**annuité constante** d'un emprunt de 100 000 € sur 7 ans à 3 %. "
        "La formule est : `annuité = capital × t / (1 - (1 + t)^(-n))`. "
        "Affichez aussi le coût total du crédit (annuité × n − capital).",
        "capital, t, n = 100000, 0.03, 7\n"
        "annuite = capital * t / (1 - (1 + t) ** -n)\n"
        "print('Annuite :', round(annuite, 2))          # ~16050.64\n"
        "cout_credit = annuite * n - capital\n"
        "print('Cout total du credit :', round(cout_credit, 2))"),
    a_retenir([
        "L'**array** NumPy applique un calcul à tous ses éléments d'un coup : c'est la **vectorisation**, rapide et concise.",
        "pandas et le machine learning reposent sur NumPy — d'où l'importance d'en saisir la logique.",
        "`np.arange`, `np.full`, `np.cumsum` construisent un tableau d'amortissement linéaire en quelques lignes.",
        "Le **dégressif** dépend de la VNC précédente → cas légitime de boucle (vectoriser quand on peut, boucler quand il le faut).",
        "**Actualiser** ramène un flux futur à aujourd'hui ; la **VAN > 0** signale un projet créateur de valeur.",
    ]),
    md("➡️ **Module suivant : Pandas, le cœur de la boîte à outils — FEC, grand livre, balance.**"),
])

# ===========================================================================
# MODULE 03 — Pandas I
# ===========================================================================
build("03_pandas_fec.ipynb", "Pandas I - FEC", [
    header("03", "Pandas I : FEC, grand livre et balance", "2 h",
        ["Comprendre le DataFrame, la structure centrale de l'analyse de donnees",
         "Charger, explorer et controler un FEC",
         "Filtrer, trier et selectionner des ecritures avec precision",
         "Reconstituer un grand livre et une balance generale par le code",
         "Verifier l'equilibre debit = credit, premier controle de tout FEC"],
        "Modules 00-02. Comprendre array et vectorisation."),
    md("""
## 1. Le DataFrame : votre tableur, sans les limites

Nous arrivons au cœur de la boîte à outils. **pandas** introduit le **DataFrame** : un
tableau de données à deux dimensions — des **lignes** (les enregistrements, ici les
lignes d'écriture) et des **colonnes** nommées (les champs : date, compte, débit,
crédit). Si vous visualisez une feuille Excel, vous visualisez un DataFrame.

La différence tient en trois mots : **échelle, fiabilité, traçabilité**.
- **Échelle** : un DataFrame avale sans broncher des millions de lignes, là où Excel
  plafonne et rame.
- **Fiabilité** : un contrôle écrit en code donne *toujours* le même résultat. Pas de
  cellule écrasée par mégarde, pas de filtre laissé actif et oublié.
- **Traçabilité** : votre notebook *est* la documentation. Chaque étape est écrite,
  relisible, rejouable. C'est le dossier de travail dont rêve tout auditeur.

Chaque colonne d'un DataFrame est une **Series** — au fond un array NumPy enrichi d'une
étiquette. Tout ce que vous avez appris au module 02 (vectorisation, `.sum()`, `.mean()`)
s'applique donc directement aux colonnes.

Commençons par générer notre terrain de jeu : un **FEC synthétique**.
"""),
    code(FEC_GENERATOR),
    md("""
## 2. Anatomie d'un FEC

Le **Fichier des Écritures Comptables** est le format normalisé que toute entreprise
doit pouvoir remettre à l'administration. Chaque ligne est une **ligne d'écriture**.
Les colonnes qui nous intéressent ici :

| Colonne | Signification |
|---------|---------------|
| `EcritureNum` | identifiant de la pièce (toutes les lignes d'une même écriture le partagent) |
| `EcritureDate` | date de l'écriture |
| `JournalCode` | journal : `AC` achats, `VE` ventes, `BQ` banque, `OD` opérations diverses |
| `CompteNum` | numéro de compte (PCG) — **du texte**, souvenez-vous |
| `Debit` / `Credit` | montants ; une ligne donnée porte l'un *ou* l'autre |
| `CompteLib` | libellé du compte |

Principe fondateur, la **partie double** : pour chaque écriture, la somme des débits
égale la somme des crédits. À l'échelle du fichier entier, **total débit = total crédit**.
C'est le tout premier contrôle que nous automatiserons.
"""),
    md("""
## 3. Les premiers réflexes : explorer avant de contrôler

Sur **tout** fichier reçu en mission, avant le moindre contrôle, on prend ses repères.
Quatre méthodes forment ce réflexe :
- `.shape` : les dimensions (lignes, colonnes) — *combien de données ai-je ?* ;
- `.head(n)` / `.tail(n)` : les premières / dernières lignes — *à quoi ça ressemble ?* ;
- `.dtypes` : le type de chaque colonne — *mes montants sont-ils bien numériques, mes
  comptes bien en texte ?* ;
- `.describe()` : les statistiques (min, max, moyenne, quartiles) — *y a-t-il des
  valeurs aberrantes, un débit négatif, un maximum surprenant ?*
"""),
    code("""
print("Dimensions (lignes, colonnes) :", fec.shape)
print("\\nType de chaque colonne :")
print(fec.dtypes)
"""),
    code("""
# Statistiques des colonnes numeriques : un premier scan d'anomalies
fec.describe(numeric_only=True).round(2)
"""),
    md("""
Lisez ce tableau en auditeur. La ligne `min` du débit et du crédit doit être `0` ou
positive : **un montant négatif serait suspect**. La ligne `max` révèle les écritures
les plus lourdes — celles que la revue regardera en priorité. En trente secondes, vous
avez une première intuition du fichier.
"""),
    md("""
## 4. Contrôle n°1 : l'équilibre Débit = Crédit

C'est LE contrôle d'intégrité d'un FEC. S'il échoue, le fichier est corrompu ou
incomplet, et toute analyse ultérieure est sans valeur. On le fait donc **en premier**.

Accéder à une colonne se fait avec des crochets : `fec["Debit"]`. On lui applique
ensuite `.sum()` — la vectorisation du module 02.
"""),
    code("""
total_debit = fec["Debit"].sum()
total_credit = fec["Credit"].sum()
ecart = round(total_debit - total_credit, 2)

print(f"Total Debit  : {total_debit:>15,.2f}")
print(f"Total Credit : {total_credit:>15,.2f}")
print(f"Ecart D - C  : {ecart:>15,.2f}")
print("\\nVerdict :", "✅ FEC EQUILIBRE" if abs(ecart) < 0.01 else "❌ DESEQUILIBRE - NE PAS EXPLOITER")
"""),
    md("""
> 🎓 *Pourquoi `abs(ecart) < 0.01` plutôt que `ecart == 0` ?* Parce que les nombres à
> virgule flottante portent de minuscules imprécisions (le fameux `0.1 + 0.2 = 0.30000...4`
> de l'informatique). On ne teste donc jamais l'égalité exacte d'un montant calculé :
> on vérifie que l'écart est **inférieur à un centime**. Réflexe à garder pour tous vos
> contrôles de montants.
"""),
    md("""
## 5. Filtrer : isoler les écritures qui vous intéressent

Filtrer, c'est sélectionner les lignes qui satisfont une condition — le « filtre »
d'Excel, mais explicite et reproductible. Le mécanisme : on écrit une **condition** sur
une colonne, qui produit une série de `True`/`False`, et on la place entre crochets pour
ne garder que les lignes `True`. C'est ce qu'on appelle le **masque booléen**.
"""),
    code("""
# Etape pedagogique : voyons le "masque" booleen lui-meme
masque_ventes = fec["JournalCode"] == "VE"
print("Les 5 premieres valeurs du masque :")
print(masque_ventes.head().to_list())

# On applique le masque pour ne garder que les ventes
ventes = fec[masque_ventes]
print("\\nNombre de lignes au journal des ventes :", len(ventes))
"""),
    code("""
# Combiner plusieurs conditions : & = ET, | = OU. ATTENTION : chaque condition
# entre parentheses (obligatoire en pandas).
gros_achats = fec[(fec["JournalCode"] == "AC") & (fec["Debit"] > 1000)]
print("Achats de plus de 1000 EUR au debit :", len(gros_achats))
gros_achats.head()
"""),
    md("""
> ⚠️ **Deux pièges classiques du filtre pandas**, à mémoriser maintenant :
> 1. On utilise `&` et `|` (pas les mots `and`/`or`, réservés aux conditions simples).
> 2. **Chaque** condition doit être entre parenthèses : `(... ) & ( ...)`. Sans elles,
>    l'ordre des opérations donne une erreur déroutante.
"""),
    md("""
## 6. Le grand livre d'un compte

Le **grand livre** d'un compte, c'est l'histoire complète de ce compte : toutes ses
écritures, dans l'ordre, avec le **solde progressif** ligne après ligne. On le construit
en trois gestes : filtrer sur le compte, trier par date, calculer le cumul de
`Débit − Crédit` avec `.cumsum()` (revu au module 02).
"""),
    code("""
def grand_livre(fec, compte):
    \"\"\"Reconstitue le grand livre d'un compte avec solde progressif.\"\"\"
    gl = fec[fec["CompteNum"] == compte].sort_values("EcritureDate").copy()
    gl["Solde_progressif"] = (gl["Debit"] - gl["Credit"]).cumsum()
    return gl[["EcritureDate", "EcritureNum", "JournalCode", "Debit", "Credit", "Solde_progressif"]]

gl_clients = grand_livre(fec, "411000")
print("Grand livre du compte 411000 (Clients) :", len(gl_clients), "lignes")
print("Solde finale du compte :", round(gl_clients["Solde_progressif"].iloc[-1], 2), "EUR")
gl_clients.tail(8).round(2)
"""),
    md("""
Le `.copy()` mérite un mot : il crée une **copie indépendante** du sous-tableau filtré.
Sans lui, pandas vous avertirait que vous modifiez une « vue » de la table d'origine —
source d'erreurs subtiles. Réflexe : quand on filtre *puis* on ajoute une colonne, on
`.copy()`.
"""),
    md("""
## 7. La balance générale : le pouvoir de `groupby`

La **balance** agrège, pour chaque compte, le total des débits, le total des crédits, et
le solde. C'est l'opération reine de l'analyse de données : **grouper puis agréger**.
En pandas, c'est `groupby`.

Le raisonnement de `groupby` se lit en une phrase : *« regroupe les lignes par compte,
puis pour chaque groupe calcule la somme des débits et des crédits »*. C'est exactement
ce qu'est une balance. Un tableau croisé dynamique Excel fait la même chose — ici en
une instruction reproductible.
"""),
    code("""
balance = (fec.groupby(["CompteNum", "CompteLib"])
              .agg(Total_Debit=("Debit", "sum"),
                   Total_Credit=("Credit", "sum"))
              .reset_index())
balance["Solde"] = (balance["Total_Debit"] - balance["Total_Credit"]).round(2)
balance = balance.sort_values("CompteNum")
balance.round(2)
"""),
    md("""
Décortiquons la syntaxe, car ce schéma reviendra constamment :
- `groupby(["CompteNum", "CompteLib"])` : on **regroupe** par compte (et on garde le
  libellé pour la lisibilité) ;
- `.agg(Total_Debit=("Debit", "sum"), ...)` : pour chaque groupe, on **agrège** ;
  `Total_Debit=("Debit", "sum")` se lit « crée une colonne *Total_Debit* égale à la
  *somme* de la colonne *Debit* » ;
- `.reset_index()` : remet les comptes en colonne ordinaire (sinon ils deviennent
  l'étiquette de ligne).

Vérification de cohérence : la somme de la colonne `Solde` de la balance doit être nulle
(puisque total débit = total crédit). Contrôlez-le — c'est un excellent réflexe.
"""),
    code("""
print("Somme des soldes de la balance :", round(balance["Solde"].sum(), 2), "(doit etre ~0)")
"""),
    exercice(
        "1) Affichez le solde du compte `512000` (Banque) à partir de la balance. "
        "2) Combien d'écritures **distinctes** (pièces) le journal `AC` contient-il ? "
        "(indice : `.nunique()` compte les valeurs uniques).",
        "# 1) Solde de la banque\n"
        "print(balance.loc[balance['CompteNum'] == '512000', 'Solde'].values)\n\n"
        "# 2) Nombre de pieces distinctes au journal des achats\n"
        "print(fec[fec['JournalCode'] == 'AC']['EcritureNum'].nunique())"),
    a_retenir([
        "Le **DataFrame** est un tableur sans limites : échelle, fiabilité, traçabilité. Chaque colonne est une Series (array NumPy étiqueté).",
        "Réflexes d'exploration : `.shape`, `.head()`, `.dtypes`, `.describe()` avant tout contrôle.",
        "Contrôle n°1 d'un FEC : **total débit = total crédit** (tester `abs(écart) < 0.01`, jamais `== 0`).",
        "**Filtrer** = masque booléen entre crochets ; combiner avec `&`/`|` et **parenthèses obligatoires**.",
        "Le **grand livre** = filtrer + trier + `.cumsum()` ; pensez au `.copy()` après un filtre.",
        "`groupby(...).agg(...)` = **grouper puis agréger** : c'est la balance, et l'outil le plus puissant de pandas.",
    ]),
    md("➡️ **Module suivant : nettoyer les données sales, joindre des fichiers, croiser dynamiquement.**"),
])

# ===========================================================================
# MODULE 04 — Pandas II
# ===========================================================================
build("04_pandas_nettoyage.ipynb", "Pandas II - Nettoyage", [
    header("04", "Pandas II : nettoyer, joindre, croiser", "2 h",
        ["Diagnostiquer la qualite d'un fichier (doublons, manquants, formats)",
         "Nettoyer methodiquement : la phase la plus chronophage d'une mission data",
         "Convertir dates et montants au bon type",
         "Joindre deux fichiers (l'equivalent fiable du RECHERCHEV)",
         "Construire des tableaux croises dynamiques par le code"],
        "Module 03. Maitrise du DataFrame et de groupby."),
    md("""
## 1. La vérité du métier : 80 % du temps, c'est du nettoyage

Une statistique souvent citée chez les data scientists : on passe **80 % de son temps à
préparer les données**, et 20 % à les analyser. En mission comptable, c'est encore plus
vrai. Les fichiers arrivent rarement propres : exports tronqués, montants au format texte
avec virgule française, dates en chaînes, doublons de saisie, cellules vides, encodages
exotiques.

Ce module est donc **stratégique**. Maîtriser le nettoyage, c'est transformer un fichier
inexploitable en matière analysable — et c'est là que se cachent déjà beaucoup
d'anomalies. Un doublon, une valeur manquante, un montant mal typé ne sont pas que des
détails techniques : ce sont **des risques comptables**.

Méthodologie en deux temps, toujours : **(1) diagnostiquer** puis **(2) corriger**. On
ne corrige jamais à l'aveugle ; on mesure d'abord l'ampleur du problème.
"""),
    code(FEC_GENERATOR),
    md("""
## 2. Diagnostiquer : voir les problèmes

Nous partons d'un extrait du FEC propre dans lequel nous **injectons volontairement** des
défauts typiques, pour apprendre à les repérer. Les outils de diagnostic :
- `.duplicated()` : repère les lignes en double ;
- `.isna()` : repère les valeurs manquantes (`NaN`, *Not a Number*) ;
- `.dtypes` : révèle un montant resté en texte.
"""),
    code("""
sale = fec.head(200).copy()
# --- Injection de defauts realistes ---
sale.loc[5, "Debit"] = None                          # une valeur manquante
sale = pd.concat([sale, sale.iloc[[10, 10]]])        # deux doublons de la ligne 10
sale["Montant_texte"] = sale["Debit"].astype(str).str.replace(".", ",", regex=False)  # virgule FR

print("Nombre de lignes            :", len(sale))
print("Doublons complets detectes  :", sale.duplicated().sum())
print("\\nValeurs manquantes par colonne :")
print(sale.isna().sum())
"""),
    md("""
Ce diagnostic chiffré est un **livrable en soi** : « le fichier reçu comporte 2 lignes
dupliquées et 1 montant manquant ». Vous documentez la qualité de la source avant de la
retraiter — exactement la rigueur attendue en revue.
"""),
    md("""
## 3. Corriger : doublons, manquants, formats

Maintenant qu'on a mesuré, on corrige, étape par étape, en gardant la trace de chaque
transformation.

- **Doublons** : `.drop_duplicates()` supprime les lignes intégralement identiques.
- **Manquants** : `.fillna(0)` remplace les vides par 0 (ici un débit manquant vaut 0) —
  mais attention, *remplacer par 0 est un choix métier*, pas un automatisme. Parfois il
  faut investiguer la ligne, pas la combler.
- **Format texte → nombre** : un montant français `"1234,56"` doit devenir `1234.56`.
  On remplace la virgule par un point, puis on convertit le type avec `.astype(float)`.
"""),
    code("""
propre = sale.drop_duplicates().copy()                 # 1. supprimer les doublons
propre["Debit"] = propre["Debit"].fillna(0)            # 2. combler le manquant (choix metier)

# 3. convertir le montant texte FR "1234,56" -> float 1234.56
propre["Montant_num"] = (propre["Montant_texte"]
                         .str.replace(",", ".", regex=False)   # virgule -> point
                         .astype(float))                       # texte -> nombre

print("Apres nettoyage :", len(propre), "lignes,", propre.duplicated().sum(), "doublon restant")
propre[["Debit", "Montant_texte", "Montant_num"]].head()
"""),
    md("""
> 🎓 *L'accesseur `.str`* : sur une colonne de texte, `.str` donne accès aux opérations
> de chaîne **vectorisées** (`.str.replace`, `.str.upper`, `.str.contains`...). C'est
> l'équivalent des fonctions texte d'Excel (SUBSTITUE, MAJUSCULE, CHERCHE), appliquées
> à toute la colonne d'un coup.
"""),
    md("""
## 4. Les dates : la clé des analyses périodiques

Une date importée est souvent du **texte**. Tant qu'elle n'est pas convertie en vraie
date, on ne peut ni trier chronologiquement de façon fiable, ni extraire le mois ou le
trimestre. `pd.to_datetime()` fait cette conversion ; ensuite, l'accesseur `.dt` ouvre
l'accès aux composantes (année, mois, trimestre, jour de la semaine).

C'est indispensable pour tout ce qui suit : TVA mensuelle, revue trimestrielle, analyse
de saisonnalité, contrôle de cut-off.
"""),
    code("""
fec["EcritureDate"] = pd.to_datetime(fec["EcritureDate"])   # texte/objet -> vraie date
fec["Annee"] = fec["EcritureDate"].dt.year
fec["Mois"] = fec["EcritureDate"].dt.month
fec["Trimestre"] = fec["EcritureDate"].dt.quarter
fec["JourSemaine"] = fec["EcritureDate"].dt.dayofweek       # 0=lundi ... 6=dimanche

fec[["EcritureDate", "Annee", "Mois", "Trimestre", "JourSemaine"]].head()
"""),
    md("""
## 5. Les jointures : enrichir ses écritures (le RECHERCHEV fiable)

Vous connaissez le `RECHERCHEV` : aller chercher, dans une autre table, l'information
correspondant à une clé. En pandas, cela s'appelle une **jointure** (`merge`), et c'est
**plus puissant et plus sûr** : pas de plage à étendre, pas de `#N/A` silencieux, gestion
explicite des correspondances manquantes.

Le principe : deux tables partagent une **clé commune** (ici `CompteNum`). `merge` colle
les colonnes de la seconde table en face des lignes de la première, là où les clés
coïncident. Illustrons en associant à chaque compte une **catégorie de charge**.
"""),
    code("""
# Table de correspondance : compte -> categorie analytique
categories = pd.DataFrame({
    "CompteNum": ["606300", "606400", "615000", "622600", "626000", "707000"],
    "Categorie": ["Entretien", "Administratif", "Entretien", "Honoraires", "Telecom", "Chiffre d'affaires"],
})

fec_enrichi = fec.merge(categories, on="CompteNum", how="left")
fec_enrichi[["CompteNum", "CompteLib", "Categorie", "Debit"]].dropna(subset=["Categorie"]).head()
"""),
    md("""
Le paramètre `how="left"` est essentiel — c'est lui qui définit le **type de jointure** :
- `how="left"` : **garder toutes les lignes du FEC**, et ajouter la catégorie quand elle
  existe (sinon vide). C'est presque toujours ce qu'on veut en compta : on ne perd aucune
  écriture.
- `how="inner"` : ne garder que les lignes ayant une correspondance des deux côtés.
- `how="outer"` : tout garder des deux tables.

Un comptable choisit `left` par défaut : **ne jamais perdre d'écriture** sans le décider
explicitement. Les comptes sans catégorie (TVA, fournisseurs...) ressortent en vide — ce
qui est aussi une information.
"""),
    md("""
## 6. Le tableau croisé dynamique en une ligne : `pivot_table`

Le TCD est sans doute votre outil Excel favori. `pandas.pivot_table` fait la même chose,
en code reproductible. On croise les **charges par catégorie (en lignes) et par trimestre
(en colonnes)**, avec la somme des débits comme valeur, et des totaux en marge.
"""),
    code("""
charges = fec_enrichi[fec_enrichi["Debit"] > 0].dropna(subset=["Categorie"])

tcd = pd.pivot_table(
    charges,
    values="Debit",        # ce qu'on agrege
    index="Categorie",     # les lignes du tableau
    columns="Trimestre",   # les colonnes
    aggfunc="sum",         # la fonction d'agregation (somme)
    fill_value=0,          # remplacer les cases vides par 0
    margins=True,          # ajouter une ligne/colonne de totaux ("All")
)
tcd.round(2)
"""),
    md("""
Mettez en regard les paramètres et un TCD Excel : `index` = champ en lignes, `columns` =
champ en colonnes, `values` = champ de valeurs, `aggfunc` = mode de synthèse (Somme),
`margins` = totaux généraux. Vous parlez déjà le langage du croisé dynamique ; vous venez
juste de l'écrire au lieu de le cliquer — donc de le **rendre reproductible et auditable**.
"""),
    exercice(
        "Construisez un tableau croisé du **chiffre d'affaires** (compte `707000`, au "
        "crédit) par **mois**. Affichez-le trié par mois.",
        "ca = fec[fec['CompteNum'] == '707000']\n"
        "resultat = ca.groupby('Mois')['Credit'].sum().round(2)\n"
        "print(resultat)\n"
        "# Variante pivot_table :\n"
        "# pd.pivot_table(ca, values='Credit', index='Mois', aggfunc='sum')"),
    a_retenir([
        "Le nettoyage est la phase la plus longue et la plus riche en anomalies : **diagnostiquer** (.duplicated, .isna, .dtypes) **puis corriger**.",
        "`.drop_duplicates()`, `.fillna()` corrigent ; remplacer un manquant par 0 est un **choix métier**, pas un réflexe.",
        "L'accesseur `.str` applique les fonctions texte à toute une colonne ; convertir `\"1234,56\"` → `1234.56` avant `.astype(float)`.",
        "`pd.to_datetime` + `.dt` débloquent mois, trimestre, jour de semaine — base des analyses périodiques.",
        "`merge` = RECHERCHEV fiable ; `how=\"left\"` par défaut pour **ne perdre aucune écriture**.",
        "`pivot_table` = le TCD en code : `index`, `columns`, `values`, `aggfunc`, `margins`.",
    ]),
    md("➡️ **Module suivant : donner à voir — visualisation et tableaux de bord.**"),
])

# ===========================================================================
# MODULE 05 — Visualisation
# ===========================================================================
build("05_visualisation.ipynb", "Visualisation", [
    header("05", "Visualisation : donner a voir les chiffres", "1 h 30",
        ["Comprendre quand et pourquoi visualiser plutot que tabuler",
         "Choisir le bon graphique selon le message (courbe, barres, camembert, boite)",
         "Construire un tableau de bord financier multi-vues",
         "Detecter visuellement une anomalie ou une saisonnalite"],
        "Modules 03-04."),
    md("""
## 1. Pourquoi visualiser ?

Un tableau de chiffres est précis mais **muet** : l'œil humain ne perçoit pas une
tendance ni une rupture dans une colonne de 12 nombres. Un graphique, lui, **fait
parler** la donnée en une fraction de seconde. En finance, la visualisation sert trois
objectifs distincts :

1. **Explorer** (pour soi) : repérer vite une anomalie, un pic, une saisonnalité, un
   point aberrant — avant même de lancer un contrôle formel.
2. **Contrôler** : un graphique de répartition révèle d'un coup d'œil un poste de charge
   disproportionné, un mois sans CA, un compte qui dérive.
3. **Communiquer** (pour autrui) : une synthèse pour la direction passe infiniment mieux
   en graphique qu'en tableau.

La règle d'or : **le graphique sert le message**. On ne décore pas, on démontre. À chaque
fois, demandez-vous *« qu'est-ce que je veux que le lecteur voie ? »*, et choisissez la
forme qui le montre le plus directement.

La librairie de référence est **matplotlib**. On l'importe sous l'alias `plt`. Sa
logique : on crée une figure, on y ajoute des éléments (courbe, titre, axes), puis on
l'affiche avec `plt.show()`.
"""),
    code(FEC_GENERATOR),
    md("""
## 2. La courbe : montrer une évolution dans le temps

La **courbe** est le graphique de l'évolution temporelle. Pour le chiffre d'affaires
mensuel, elle répond immédiatement à « la tendance est-elle haussière ? y a-t-il un creux
saisonnier ? un mois aberrant ? ». On prépare d'abord la donnée (CA par mois, vu au module
03), puis on trace.
"""),
    code("""
import matplotlib.pyplot as plt

fec["EcritureDate"] = pd.to_datetime(fec["EcritureDate"])
fec["Mois"] = fec["EcritureDate"].dt.month
ca_mensuel = fec[fec["CompteNum"] == "707000"].groupby("Mois")["Credit"].sum()

plt.figure(figsize=(10, 4))                 # taille de la figure (largeur, hauteur)
plt.plot(ca_mensuel.index, ca_mensuel.values, marker="o", color="#2E7D32")
plt.title("Chiffre d'affaires mensuel")
plt.xlabel("Mois")
plt.ylabel("CA (EUR)")
plt.grid(alpha=0.3)                          # grille legere pour lire les valeurs
plt.show()
"""),
    md("""
Chaque ligne a un rôle : `figure(figsize=...)` dimensionne, `plot(...)` trace, `title`/
`xlabel`/`ylabel` **donnent du sens** (un axe sans titre est inutilisable), `grid` aide
la lecture. Ne négligez jamais les titres et légendes : un graphique non légendé est une
faute professionnelle, comme un tableau sans en-tête de colonne.
"""),
    md("""
## 3. Les barres : comparer des catégories

Quand on compare des **catégories** (et non une évolution), la **barre** est reine. Ici,
la répartition des charges par poste. On trie les valeurs pour que le graphique se lise
du plus petit au plus grand — un graphique trié vaut deux fois mieux.
"""),
    code("""
comptes_charges = ["606300", "606400", "615000", "622600", "626000"]
charges = (fec[fec["CompteNum"].isin(comptes_charges)]
           .groupby("CompteLib")["Debit"].sum().sort_values())

plt.figure(figsize=(10, 4))
plt.barh(charges.index, charges.values, color="#1565C0")  # barh = barres HORIZONTALES
plt.title("Repartition des charges par poste")
plt.xlabel("Montant (EUR)")
plt.tight_layout()                            # evite que les libelles soient coupes
plt.show()
"""),
    md("""
> 💡 *Barres horizontales (`barh`) ou verticales (`bar`) ?* Quand les libellés sont longs
> (des noms de comptes), l'horizontal les rend lisibles sans les incliner. Petit détail,
> grand confort de lecture.
"""),
    md("""
## 4. Le camembert : montrer une structure (avec parcimonie)

Le **camembert** montre la part de chaque élément dans un tout (100 %). Il est efficace
pour 3 à 6 parts ; au-delà, il devient illisible et une barre fait mieux. Utilisé à bon
escient, il répond bien à « quelle est la structure de mes charges ? ».
"""),
    code("""
plt.figure(figsize=(6, 6))
plt.pie(charges.values, labels=charges.index, autopct="%1.1f%%", startangle=90)
plt.title("Structure des charges")
plt.show()
"""),
    md("""
## 5. Le tableau de bord : plusieurs vues en une figure

En revue, on ne regarde pas un indicateur isolé mais un **ensemble**. `plt.subplots`
crée une grille de graphiques — un véritable tableau de bord. Ici, CA et achats côte à
côte, pour confronter produits et charges d'un coup d'œil.
"""),
    code("""
ca = fec[fec.CompteNum == "707000"].groupby("Mois")["Credit"].sum()
achats = fec[fec.JournalCode == "AC"].groupby(fec.Mois)["Debit"].sum()

fig, axes = plt.subplots(1, 2, figsize=(13, 4))     # 1 ligne, 2 colonnes de graphiques
axes[0].plot(ca.index, ca.values, marker="o", color="#2E7D32")
axes[0].set_title("CA mensuel")
axes[1].bar(achats.index, achats.values, color="#C62828")
axes[1].set_title("Achats mensuels")
for a in axes:
    a.grid(alpha=0.3)
    a.set_xlabel("Mois")
plt.tight_layout()
plt.show()
"""),
    md("""
Notez le changement de syntaxe : avec plusieurs graphiques, on agit sur chaque sous-axe
`axes[0]`, `axes[1]`, et les méthodes prennent le préfixe `set_` (`set_title`, `set_xlabel`).
C'est la forme « orientée objet » de matplotlib, celle qu'on privilégie dès qu'il y a
plus d'un graphique.
"""),
    md("""
## 6. Seaborn : la statistique visuelle élégante

**Seaborn** est une surcouche de matplotlib, pensée pour les graphiques statistiques.
La **boîte à moustaches** (*boxplot*) y excelle : elle résume la distribution d'une
variable — médiane, quartiles, et surtout les **points aberrants** (au-delà des
moustaches). Pour un auditeur, c'est un détecteur visuel d'anomalies de montants.
"""),
    code("""
import seaborn as sns
sns.set_theme(style="whitegrid")

achats_lignes = fec[fec["Debit"] > 0]
plt.figure(figsize=(10, 4))
sns.boxplot(data=achats_lignes, x="JournalCode", y="Debit")
plt.title("Dispersion des montants au debit, par journal")
plt.ylim(0, achats_lignes["Debit"].quantile(0.95))   # on zoome sous le 95e centile pour la lisibilite
plt.show()
"""),
    md("""
Lecture d'un boxplot : la **ligne centrale** est la médiane, la **boîte** couvre la moitié
centrale des montants (du 1er au 3e quartile), les **moustaches** délimitent la plage
normale, et les **points isolés** au-delà sont des montants atypiques — candidats naturels
à un examen. Vous reverrez cette idée, formalisée statistiquement, au module 09
(détection d'anomalies).
"""),
    exercice(
        "Tracez l'évolution **cumulée** du CA sur l'année (le CA atteint en fin de chaque "
        "mois). Indice : `.cumsum()` sur le CA mensuel, puis une courbe.",
        "ca = fec[fec.CompteNum == '707000'].groupby('Mois')['Credit'].sum().cumsum()\n"
        "plt.figure(figsize=(10, 4))\n"
        "plt.plot(ca.index, ca.values, marker='o')\n"
        "plt.title('CA cumule sur l\\'annee'); plt.xlabel('Mois'); plt.ylabel('CA cumule')\n"
        "plt.grid(alpha=0.3); plt.show()"),
    a_retenir([
        "On visualise pour **explorer, contrôler, communiquer** — le graphique sert le message, jamais la décoration.",
        "**Courbe** = évolution dans le temps ; **barres** = comparaison de catégories (triées) ; **camembert** = structure (3-6 parts max).",
        "Toujours titrer et légender les axes : un graphique non légendé est inexploitable.",
        "`plt.subplots` assemble un **tableau de bord** multi-vues (syntaxe `axes[i].set_...`).",
        "Le **boxplot** (seaborn) résume une distribution et fait ressortir visuellement les **montants aberrants**.",
    ]),
    md("➡️ **Module suivant : la revue de cycle automatisée — le cœur métier.**"),
])

# ===========================================================================
# MODULE 06 — Revue de cycle
# ===========================================================================
build("06_revue_de_cycle.ipynb", "Revue de cycle", [
    header("06", "Revue de cycle : controles automatises et detection d'anomalies", "2 h 30",
        ["Transformer les controles de revue manuels en controles automatiques reproductibles",
         "Controler la sequence et l'integrite des pieces",
         "Detecter les doublons de saisie",
         "Appliquer la loi de Benford pour reperer des montants suspects",
         "Identifier les ecritures inhabituelles (week-end, montants ronds, cut-off)",
         "Produire une synthese de revue reutilisable d'une mission a l'autre"],
        "Modules 03-05. C'est le module qui assemble tout le metier."),
    md("""
## 1. L'esprit du module : industrialiser la revue

Jusqu'ici, vous avez acquis les briques (DataFrame, filtres, groupby, dates, graphiques).
Ce module les **assemble au service du métier**. L'idée centrale : un contrôle de revue
que vous faites « à la main » chaque mois — vérifier une numérotation, traquer un doublon,
repérer une écriture le 31 décembre à 23 h — peut être écrit **une fois** en Python, puis
**rejoué en quelques secondes** sur n'importe quel FEC.

Le bénéfice n'est pas que le temps gagné. C'est l'**exhaustivité** (on teste 100 % des
lignes, pas un échantillon), la **reproductibilité** (même contrôle, même résultat,
documenté), et la capacité à appliquer des méthodes que la revue manuelle ne permet pas
(comme l'analyse statistique de Benford).

> 📌 Gardez à l'esprit : ces contrôles **ne remplacent pas votre jugement**. Ils
> **ciblent** votre attention. Le code lève des drapeaux ; c'est vous qui décidez si un
> drapeau est une vraie anomalie. L'outil étend votre regard, il ne le remplace pas.
"""),
    code(FEC_GENERATOR),
    md("""
## 2. Contrôle de séquence : la numérotation est-elle continue ?

Une numérotation de pièces doit être **continue et sans trou**. Un numéro manquant peut
trahir une pièce supprimée, annulée sans trace, ou une rupture du système de saisie.
C'est un contrôle d'intégrité classique du contrôle interne.

Technique : on extrait la partie numérique des numéros de pièces, on regarde la plage
`[min, max]`, et on cherche les entiers absents.
"""),
    code("""
import numpy as np
fec["EcritureDate"] = pd.to_datetime(fec["EcritureDate"])

# Numeros de pieces du journal des ventes, dedoublonnes et tries
pieces_ve = fec[fec["JournalCode"] == "VE"]["EcritureNum"].drop_duplicates()
numeros = pieces_ve.str.extract(r"(\\d{5})$").astype(int)[0].sort_values().values

plage_attendue = set(range(numeros.min(), numeros.max() + 1))
trous = sorted(plage_attendue - set(numeros))

print("Pieces VE presentes :", len(numeros))
print("Plage theorique     :", numeros.min(), "a", numeros.max())
print("Numeros manquants   :", len(trous))
print("Exemples            :", trous[:10])
"""),
    md("""
> 🎓 *`str.extract(r"(\\d{5})$")`* utilise une **expression régulière** : `\\d{5}` signifie
> « 5 chiffres », et `$` « à la fin de la chaîne ». Les regex sont l'outil universel
> d'extraction de motifs dans du texte (numéros, références, codes). Un investissement qui
> rapporte : un seul motif peut nettoyer ou contrôler des milliers de libellés.
"""),
    md("""
## 3. Détecter les doublons de saisie

Une même facture saisie deux fois gonfle les charges et la TVA déductible. Le doublon
« parfait » (toutes colonnes identiques) est facile ; le plus fréquent est le doublon
**partiel** : même date, même compte, même montant, mais numéro de pièce différent. On le
traque sur une **clé métier** choisie.
"""),
    code("""
cle = ["EcritureDate", "CompteNum", "Debit"]
candidats = fec[fec["Debit"] > 0]
doublons = candidats[candidats.duplicated(subset=cle, keep=False)].sort_values(cle)

print("Lignes potentiellement dupliquees (meme date + compte + montant) :", len(doublons))
doublons.head(8)
"""),
    md("""
Le paramètre `keep=False` est important : il marque **toutes** les occurrences d'un
doublon (pas seulement les répétitions), pour qu'on puisse les comparer entre elles. Ces
lignes sont des **candidats** : à vous de vérifier s'il s'agit de vrais doublons ou de
deux opérations légitimes identiques (deux pleins d'essence le même jour, par exemple).
"""),
    md("""
## 4. La loi de Benford : le détecteur statistique de manipulation

Voici un outil que la revue manuelle ne permet pas, et qui impressionne par son
efficacité. La **loi de Benford** est une régularité mathématique : dans de larges
ensembles de montants « naturels » (factures, dépenses, populations...), le **premier
chiffre** n'est pas équiréparti. Le **1** apparaît dans ~30,1 % des cas, le **2** dans
~17,6 %, ... et le **9** dans seulement ~4,6 %.

Pourquoi ? Parce que les montants couvrent plusieurs ordres de grandeur, et qu'il faut
« plus longtemps » pour passer de 100 à 200 (donc commencer par 1) que de 900 à 1000.
La conséquence pratique : des montants **inventés ou manipulés** par un fraudeur tendent
à *ne pas* suivre cette loi (les humains répartissent les chiffres trop uniformément). Un
écart marqué à Benford est un **signal d'alerte** — pas une preuve, un signal.
"""),
    code("""
montants = fec.loc[fec["Debit"] > 0, "Debit"]

# Extraire le premier chiffre significatif de chaque montant
premiers = (montants.astype(str).str.replace(".", "", regex=False)
            .str.lstrip("0").str[0])
premiers = premiers[premiers.str.isdigit()].astype(int)

observe = premiers.value_counts(normalize=True).sort_index().reindex(range(1, 10), fill_value=0)
benford = np.log10(1 + 1 / np.arange(1, 10))     # la formule theorique de Benford

comparaison = pd.DataFrame({
    "Observe_%": (observe.values * 100).round(1),
    "Benford_%": (benford * 100).round(1),
}, index=range(1, 10))
comparaison["Ecart_pts"] = (comparaison["Observe_%"] - comparaison["Benford_%"]).round(1)
comparaison
"""),
    code("""
import matplotlib.pyplot as plt
x = np.arange(1, 10)
plt.figure(figsize=(10, 4))
plt.bar(x - 0.2, observe.values * 100, width=0.4, label="Observe", color="#1565C0")
plt.bar(x + 0.2, benford * 100, width=0.4, label="Benford (theorique)", color="#FB8C00")
plt.title("Loi de Benford - distribution du premier chiffre")
plt.xlabel("Premier chiffre"); plt.ylabel("Frequence (%)")
plt.xticks(x); plt.legend(); plt.show()
"""),
    md("""
Sur nos données simulées (qui suivent un processus naturel), l'observé colle bien à la
théorie : c'est rassurant. Sur un vrai fichier, un **pic anormal** sur un chiffre — par
exemple beaucoup trop de montants commençant par 4 ou 5, juste sous un seuil de validation
à 5 000 € — orienterait la revue vers une possible fragmentation de dépenses. La colonne
`Ecart_pts` est votre boussole : plus elle est élevée en valeur absolue, plus le chiffre
mérite l'attention.
"""),
    md("""
## 5. Les écritures inhabituelles : où le risque se cache

Certaines caractéristiques rendent une écriture **statistiquement atypique**, donc digne
d'examen :
- passée un **week-end** (peu d'activité légitime de saisie ces jours-là) ;
- d'un **montant parfaitement rond** (les vraies factures tombent rarement sur 5 000,00 € pile) ;
- concentrée en **fin de période** (risque de rattachement, cut-off).

Aucun de ces critères n'est une faute en soi ; mais leur **cumul** ou leur volume signale
où regarder. Nous avons préparé les composantes de date au module 04 ; réutilisons-les.
"""),
    code("""
fec["JourSemaine"] = fec["EcritureDate"].dt.dayofweek
weekend = fec[fec["JourSemaine"] >= 5]                          # 5=samedi, 6=dimanche
ronds = fec[(fec["Debit"] > 0) & (fec["Debit"] % 1000 == 0)]   # multiples de 1000

print("Ecritures passees le week-end   :", weekend["EcritureNum"].nunique())
print("Lignes a montant rond (x1000)   :", len(ronds))
ronds.head()
"""),
    md("""
## 6. Le contrôle de cut-off (séparation des exercices)

Le **cut-off** vérifie que chaque opération est rattachée au bon exercice. Une
concentration anormale d'écritures sur les tout derniers jours de l'année peut révéler des
rattachements de complaisance (gonfler ou lisser un résultat). On isole donc les écritures
du 28 au 31 décembre et on les examine par journal.
"""),
    code("""
fec["Mois"] = fec["EcritureDate"].dt.month
fec["Jour"] = fec["EcritureDate"].dt.day
fin_exercice = fec[(fec["Mois"] == 12) & (fec["Jour"] >= 28)]

print("Ecritures du 28 au 31 decembre :", fin_exercice["EcritureNum"].nunique())
fin_exercice.groupby("JournalCode")["Debit"].agg(["count", "sum"]).round(2)
"""),
    md("""
## 7. La synthèse de revue : capitaliser en un outil

Voici l'aboutissement : on **rassemble tous les indicateurs** dans une fonction unique,
qui produit un mini-rapport. Écrite une fois, elle s'applique à n'importe quel FEC. C'est
le premier vrai « outil de mission » de votre boîte — on le généralisera en classe complète
au module 10.
"""),
    code("""
def synthese_revue(fec):
    \"\"\"Produit une synthese chiffree de revue a partir d'un FEC.\"\"\"
    f = fec.copy()
    f["EcritureDate"] = pd.to_datetime(f["EcritureDate"])
    indicateurs = {
        "Lignes": len(f),
        "Ecart Debit-Credit": round(f.Debit.sum() - f.Credit.sum(), 2),
        "Ecritures week-end": int(f[f.EcritureDate.dt.dayofweek >= 5].EcritureNum.nunique()),
        "Montants ronds (>=1000)": int(((f.Debit > 0) & (f.Debit % 1000 == 0)).sum()),
        "Doublons (date+compte+debit)": int(f[f.Debit > 0].duplicated(["EcritureDate", "CompteNum", "Debit"]).sum()),
    }
    return pd.Series(indicateurs, name="Synthese de revue")

synthese_revue(fec)
"""),
    exercice(
        "Ajoutez à `synthese_revue` un indicateur « Grosses écritures » : le nombre de "
        "lignes dont le débit dépasse 10 000 €.",
        "# Dans le dictionnaire 'indicateurs', ajoutez :\n"
        "#   'Grosses ecritures (>10000)': int((f.Debit > 10000).sum()),\n"
        "print(int((fec.Debit > 10000).sum()))"),
    a_retenir([
        "Un contrôle de revue manuel devient un contrôle **automatique, exhaustif, reproductible** — qui cible votre jugement sans le remplacer.",
        "**Séquence** : chercher les trous de numérotation (regex `\\d{5}$`) ; **doublons** : sur une clé métier avec `duplicated(keep=False)`.",
        "**Loi de Benford** : la distribution du 1er chiffre des montants naturels ; un écart marqué est un signal d'alerte de manipulation.",
        "**Écritures atypiques** : week-end, montants ronds, cut-off de fin d'exercice — à cumuler comme faisceau d'indices.",
        "Capitaliser dans une **fonction de synthèse** réutilisable d'une mission à l'autre.",
    ]),
    md("➡️ **Module suivant : appliquer ces contrôles au cycle TVA et à la fiscalité.**"),
])

# ===========================================================================
# MODULE 07 — TVA & fiscalite
# ===========================================================================
build("07_tva_fiscalite.ipynb", "TVA & fiscalite", [
    header("07", "TVA & fiscalite : controles de coherence automatises", "2 h",
        ["Reconstituer la TVA collectee et deductible directement depuis le FEC",
         "Controler le taux implicite de chaque vente",
         "Construire un rapprochement mensuel type CA3",
         "Detecter les anomalies de taux et de coefficient de deduction"],
        "Modules 03-04. Notions de groupby et de pivot."),
    md("""
## 1. La TVA vue comme un problème de données

La TVA est, par nature, un mécanisme arithmétique et déclaratif : on **collecte** la TVA
sur les ventes, on **déduit** celle sur les achats, et on reverse la différence à l'État.
Chaque maillon laisse une trace comptable précise — comptes `445710` (collectée),
`445660` (déductible), `445510` (à décaisser). C'est donc un terrain idéal pour
l'automatisation : tout est dans le FEC, et tout obéit à des règles vérifiables.

L'enjeu d'une revue TVA est double : s'assurer que la TVA **comptabilisée** est correcte
(bons taux, bonnes bases), et qu'elle est **cohérente** avec ce qui a été **déclaré**.
Une erreur de TVA se chiffre vite, et l'administration la sanctionne. Automatiser ces
contrôles, c'est sécuriser un risque à fort enjeu.

Ce module applique au cycle TVA tout ce que vous savez déjà : filtrer, grouper, croiser,
contrôler une cohérence.
"""),
    code(FEC_GENERATOR),
    md("""
## 2. Reconstituer la TVA depuis le FEC

Premier réflexe : repartir des comptes de TVA pour reconstruire les agrégats déclaratifs.
La TVA collectée est au **crédit** du compte `445710`, la déductible au **débit** du
`445660`. La différence est la TVA à décaisser.
"""),
    code("""
collectee  = fec.loc[fec.CompteNum == "445710", "Credit"].sum()
deductible = fec.loc[fec.CompteNum == "445660", "Debit"].sum()
base_ca    = fec.loc[fec.CompteNum == "707000", "Credit"].sum()
a_decaisser = collectee - deductible

print(f"Base CA (HT, compte 707) : {base_ca:>14,.2f}")
print(f"TVA collectee  (445710)  : {collectee:>14,.2f}")
print(f"TVA deductible (445660)  : {deductible:>14,.2f}")
print(f"{'-'*40}")
print(f"TVA a decaisser          : {a_decaisser:>14,.2f}")
"""),
    md("""
En trois lignes, vous avez l'ossature d'une déclaration. Sur un vrai dossier, ces montants
doivent **se rapprocher** des CA3 effectivement déposées. Tout écart est un point de
revue : oubli de déclaration, décalage de période, erreur de saisie.
"""),
    md("""
## 3. Le contrôle du taux implicite : traquer les erreurs de taux

Voici un contrôle puissant et impossible à mener à la main sur un gros volume. Pour
**chaque vente**, le rapport `TVA / HT` doit retomber sur un **taux légal** (20 %, 10 %,
5,5 %, 2,1 %, ou 0 %). Un taux « implicite » de 18,3 % ou 12 % signale une erreur de
saisie, un mauvais paramétrage, ou une opération mal qualifiée.

Difficulté technique : dans le FEC, le HT et la TVA d'une même vente sont sur des **lignes
différentes**. Il faut donc d'abord **regrouper par pièce** pour reconstituer le couple
(HT, TVA). On utilise un `pivot_table` qui met chaque compte en colonne.
"""),
    code("""
import numpy as np
ventes = fec[fec.JournalCode == "VE"].copy()

# Reconstituer, par piece, le HT (credit du 707) et la TVA (credit du 445710)
piv = ventes.pivot_table(index="EcritureNum", columns="CompteNum",
                         values="Credit", aggfunc="sum", fill_value=0)
controle = pd.DataFrame({"HT": piv.get("707000", 0), "TVA": piv.get("445710", 0)})
controle = controle[controle.HT > 0].copy()
controle["Taux_implicite_%"] = (controle.TVA / controle.HT * 100).round(2)

# Le taux tombe-t-il sur un taux legal (a 0,2 point pres, pour les arrondis) ?
taux_legaux = [20.0, 10.0, 5.5, 2.1, 0.0]
controle["Taux_valide"] = controle["Taux_implicite_%"].apply(
    lambda t: any(abs(t - legal) < 0.2 for legal in taux_legaux))

print("Pieces de vente analysees   :", len(controle))
print("Taux NON standard detectes  :", int((~controle.Taux_valide).sum()))
controle.head()
"""),
    md("""
> 🎓 *`apply(lambda t: ...)`* applique une petite fonction à chaque valeur d'une colonne.
> Le `lambda` est une fonction « jetable » écrite en une ligne : ici, « ce taux est-il à
> moins de 0,2 point d'un taux légal ? ». La tolérance de 0,2 point absorbe les arrondis
> au centime. C'est un motif que vous réutiliserez pour tout contrôle « la valeur
> appartient-elle à un ensemble autorisé ? ».
"""),
    md("""
## 4. Le rapprochement mensuel type CA3

La CA3 est mensuelle. Reconstituons une **mini-CA3** : pour chaque mois, TVA collectée,
déductible et à décaisser. C'est un `groupby` par mois sur chacun des deux comptes de TVA,
assemblés en un tableau de pilotage.
"""),
    code("""
fec["EcritureDate"] = pd.to_datetime(fec["EcritureDate"])
fec["Mois"] = fec["EcritureDate"].dt.month

ca3 = pd.DataFrame({
    "TVA_collectee":  fec[fec.CompteNum == "445710"].groupby("Mois")["Credit"].sum(),
    "TVA_deductible": fec[fec.CompteNum == "445660"].groupby("Mois")["Debit"].sum(),
}).fillna(0)
ca3["TVA_a_decaisser"] = (ca3.TVA_collectee - ca3.TVA_deductible).round(2)
ca3.round(2)
"""),
    code("""
import matplotlib.pyplot as plt
ax = ca3[["TVA_collectee", "TVA_deductible"]].plot(kind="bar", figsize=(11, 4),
                                                   color=["#2E7D32", "#C62828"])
ax.set_title("TVA collectee vs deductible par mois")
ax.set_xlabel("Mois"); ax.set_ylabel("EUR")
plt.tight_layout(); plt.show()
"""),
    md("""
Ce tableau et ce graphique sont directement exploitables en réunion : ils montrent la
saisonnalité de la TVA, repèrent un mois où la déductible explose (gros investissement ?
ou erreur ?), et préparent le rapprochement avec les déclarations effectives.
"""),
    md("""
## 5. Contrôle de cohérence globale : TVA vs CA

Dernier garde-fou, macro cette fois. La TVA collectée doit être **cohérente avec le CA**
multiplié par un taux moyen plausible. Si votre mix d'activité est majoritairement à 20 %
avec un peu de 10 % et 5,5 %, le taux moyen implicite global doit se situer dans une
fourchette raisonnable (~5 % à 21 %). En dehors, c'est qu'une base est mal déclarée ou
qu'un flux est mal qualifié.
"""),
    code("""
taux_moyen = collectee / base_ca if base_ca else 0
print(f"Taux moyen implicite global : {taux_moyen * 100:.2f}%")
print("Diagnostic :", "coherent" if 0.05 < taux_moyen < 0.21 else "INCOHERENT - a investiguer")
"""),
    exercice(
        "Identifiez les mois en **crédit de TVA** (TVA à décaisser négative, donc "
        "reportable) à partir du tableau `ca3`.",
        "credits = ca3[ca3.TVA_a_decaisser < 0]\n"
        "if credits.empty:\n"
        "    print('Aucun mois en credit de TVA sur la periode.')\n"
        "else:\n"
        "    print(credits)"),
    a_retenir([
        "La TVA est un mécanisme arithmétique et tracé : idéale à automatiser depuis le FEC (comptes 445710 / 445660 / 445510).",
        "**Taux implicite** : pour chaque vente, `TVA/HT` doit retomber sur un taux légal (tolérance d'arrondi via `apply`+`lambda`).",
        "Le HT et la TVA d'une vente sont sur des lignes distinctes → **regrouper par pièce** (`pivot_table`) avant de contrôler.",
        "Une **mini-CA3** mensuelle (`groupby` par mois) prépare le rapprochement avec les déclarations réelles.",
        "Contrôle macro : le **taux moyen implicite** (TVA collectée / CA) doit rester dans une fourchette plausible.",
    ]),
    md("➡️ **Module suivant : le machine learning supervisé.**"),
])

# ===========================================================================
# MODULE 08 — ML supervise
# ===========================================================================
build("08_ml_supervise.ipynb", "ML supervise", [
    header("08", "Machine Learning supervise : apprendre a classer et a predire", "2 h 30",
        ["Comprendre ce qu'est l'apprentissage supervise et son vocabulaire",
         "Distinguer classification et regression",
         "Saisir la logique train/test et pourquoi elle est non negociable",
         "Entrainer un classifieur d'ecritures et l'evaluer honnetement",
         "Predire un montant par regression"],
        "Modules 03-05. Aisance avec pandas. Pas de mathematiques avancees requises."),
    md("""
## 1. Qu'est-ce que le machine learning, vraiment ?

Débroussaillons le terme, souvent entouré de mystère. Le **machine learning**
(apprentissage automatique) consiste à laisser un programme **découvrir des régularités
dans des données**, au lieu de lui dicter des règles explicites.

Comparez deux approches pour décider si une écriture doit être contrôlée :
- **Approche par règles** (ce qu'on a fait au module 06) : *vous* écrivez les critères
  (« si montant > 5000 et week-end, alors alerter »). Transparente, mais limitée à ce que
  vous avez anticipé.
- **Approche par apprentissage** : vous montrez au programme des **milliers d'exemples
  déjà étiquetés** (« cette écriture-ci était anormale, celle-là normale »), et il
  **déduit lui-même** les régularités, y compris des combinaisons que vous n'auriez pas
  pensé à formuler.

Le ML ne remplace pas votre expertise — il l'**amplifie** sur les volumes et les
combinaisons complexes. Et il reste, au fond, des **mathématiques sur des tableaux de
nombres** : exactement les arrays NumPy et les DataFrames que vous maîtrisez maintenant.
"""),
    md("""
## 2. Le vocabulaire indispensable

Quatre mots à poser une fois pour toutes :

- **Features** (variables explicatives) : les colonnes d'entrée, ce à partir de quoi on
  prédit (montant, journal, jour de la semaine...).
- **Cible** (*target*, *label*) : ce qu'on cherche à prédire (la catégorie de l'écriture,
  le montant attendu).
- **Modèle** : la « formule » que l'algorithme apprend en reliant les features à la cible.
- **Entraînement** (*fit*) : la phase où le modèle ajuste ses paramètres sur les exemples.

Et deux familles de problèmes :
- **Classification** : prédire une **catégorie** (type de charge ; écriture à contrôler
  oui/non). La cible est qualitative.
- **Régression** : prédire un **nombre** (le montant attendu d'une facture). La cible est
  quantitative.
"""),
    md("""
## 3. La règle d'or : séparer entraînement et test

Voici le principe le plus important du module, celui qu'on ne transgresse jamais. Pour
savoir si un modèle est bon, il faut l'évaluer sur des données **qu'il n'a jamais vues
pendant l'apprentissage**.

L'analogie : un étudiant à qui on donne le corrigé avant l'examen aura 20/20 — sans rien
avoir appris. Si vous évaluez un modèle sur les mêmes données qui ont servi à l'entraîner,
il peut « réciter » au lieu de « comprendre » : c'est le **surapprentissage**
(*overfitting*). Il brillera sur le passé et échouera sur le futur.

La parade : on **coupe les données en deux** — un jeu d'**entraînement** (train, ~75 %)
pour apprendre, un jeu de **test** (~25 %) gardé sous scellés pour évaluer. La fonction
`train_test_split` de scikit-learn fait cette coupe au hasard.
"""),
    code(FEC_GENERATOR),
    md("""
## 4. Cas concret : classer automatiquement des écritures d'achat

Objectif métier : prédire la **catégorie analytique** d'une écriture d'achat. Utile pour
pré-affecter des écritures, ou pour **repérer une affectation incohérente** (le modèle
prédit « Honoraires » là où c'est saisi en « Télécom » → à vérifier).

On construit d'abord le jeu **étiqueté** : chaque écriture reçoit sa catégorie connue (la
« vérité terrain »), qui servira de cible.
"""),
    code("""
import numpy as np
mapping = {"606300": "Entretien", "606400": "Administratif", "615000": "Entretien",
           "622600": "Honoraires", "626000": "Telecom"}
data = fec[fec.CompteNum.isin(mapping)].copy()
data["Categorie"] = data["CompteNum"].map(mapping)          # la cible
data["Montant"] = data["Debit"]
data["Journal_code"] = data["JournalCode"].astype("category").cat.codes  # texte -> code numerique

print("Repartition des categories (la cible) :")
print(data["Categorie"].value_counts())
"""),
    md("""
> 🎓 *Pourquoi `cat.codes` ?* Les algorithmes ne calculent que sur des **nombres**. On
> transforme donc la variable texte `JournalCode` en codes numériques. C'est l'**encodage**,
> une étape systématique de préparation des features.
"""),
    md("""
## 5. Préparer X / y et découper

Convention universelle : `X` = la matrice des **features**, `y` = le **vecteur cible**.
Puis on découpe en train/test.

Choix pédagogique assumé : on prend comme features le **montant** et le **journal**, mais
**pas le compte** — car le compte détermine mécaniquement la catégorie (ce serait donner
le corrigé). On se met volontairement dans un cas réaliste et difficile, où l'info est
incomplète.
"""),
    code("""
from sklearn.model_selection import train_test_split

X = data[["Montant", "Journal_code"]]     # features
y = data["Categorie"]                     # cible

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=0)  # random_state fixe le tirage (reproductible)

print("Echantillon d'entrainement :", X_train.shape[0], "lignes")
print("Echantillon de test        :", X_test.shape[0], "lignes")
"""),
    md("""
## 6. Entraîner un arbre de décision et l'évaluer honnêtement

L'**arbre de décision** est le modèle idéal pour débuter : il imite un raisonnement par
questions successives (« le montant dépasse-t-il X ? si oui... »), et il est **lisible**.

Deux temps : `fit` (apprendre sur le train), puis `predict` + évaluation sur le test. La
métrique de base en classification est l'**accuracy** (taux de bonnes prédictions). La
**matrice de confusion** détaille, elle, *quelles* catégories sont confondues.
"""),
    code("""
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

clf = DecisionTreeClassifier(max_depth=4, random_state=0)
clf.fit(X_train, y_train)                 # APPRENTISSAGE sur le train uniquement

predictions = clf.predict(X_test)         # PREDICTION sur le test (jamais vu)
print("Accuracy sur le test :", round(accuracy_score(y_test, predictions), 3))
print("\\nDetail par categorie :")
print(classification_report(y_test, predictions, zero_division=0))
"""),
    md("""
**Lisez ce résultat en esprit critique.** L'accuracy est modeste. Et c'est une **leçon,
pas un échec** : avec seulement le montant et le journal, on *ne peut pas* bien distinguer
« Entretien » de « Honoraires » — l'information discriminante n'est pas dans les features.

C'est LE message central du machine learning appliqué : **la qualité du modèle dépend
d'abord de la qualité des features**, pas de la sophistication de l'algorithme. En
conditions réelles, on ajouterait le **libellé** de l'écriture, le **tiers**, l'historique.
La section suivante le démontre.
"""),
    md("""
## 7. Le vrai levier métier : classer à partir du libellé

En comptabilité, l'information la plus discriminante est souvent le **libellé** de
l'écriture (« Facture EDF électricité », « Honoraires avocat »). On apprend ici à prédire
l'imputation directement depuis ce texte. Deux étapes : **vectoriser** le texte (le
transformer en nombres via un « sac de mots »), puis **classer**.
"""),
    code("""
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

# Mini jeu d'apprentissage : libelle -> compte d'imputation
libelles = ["Facture EDF electricite", "Loyer bureau", "Honoraires avocat",
            "Abonnement telephone", "Fournitures papeterie", "Facture gaz GRDF",
            "Conseil juridique cabinet", "Forfait mobile", "Cartouches imprimante", "Loyer entrepot"]
comptes  = ["606100", "613200", "622600",
            "626000", "606400", "606100",
            "622600", "626000", "606400", "613200"]

modele = make_pipeline(CountVectorizer(), MultinomialNB())
modele.fit(libelles, comptes)

# Test sur des libelles nouveaux
nouveaux = ["facture electricite", "honoraires conseil juridique", "abonnement telephone mobile"]
for lib in nouveaux:
    print(f"{lib:40s} -> compte predit : {modele.predict([lib])[0]}")
"""),
    md("""
Le modèle **généralise** : il impute correctement « facture electricite » alors qu'il n'a
vu que « Facture EDF electricite ». C'est cela, apprendre — pas mémoriser, mais saisir un
motif. Un `make_pipeline` enchaîne automatiquement la vectorisation puis la
classification : un objet unique, propre, réutilisable.
"""),
    md("""
## 8. La régression : prédire un nombre

Changeons de famille. La **régression** prédit une valeur continue. Illustration : un
modèle qui apprend la relation entre HT et TTC. On lui donne des couples (HT, TTC) bruités,
et il doit retrouver le coefficient ~1,20.
"""),
    code("""
from sklearn.linear_model import LinearRegression

ht = np.random.gamma(2, 500, 300).reshape(-1, 1)        # 300 montants HT
ttc = ht.ravel() * 1.2 + np.random.normal(0, 5, 300)    # TTC = HT*1.2 + un peu de bruit

reg = LinearRegression().fit(ht, ttc)
print("Coefficient appris :", round(reg.coef_[0], 4), "(la verite est 1.20)")
print("Prediction du TTC pour un HT de 1000 :", round(reg.predict([[1000]])[0], 2))
"""),
    md("""
Le modèle retrouve un coefficient très proche de 1,20 malgré le bruit : il a **appris la
règle sous-jacente** à partir des seuls exemples. Transposé au métier, ce type de
régression sert à prédire un montant attendu (et donc à signaler les écarts), estimer une
provision, modéliser une charge en fonction d'inducteurs.
"""),
    exercice(
        "Remplacez l'arbre de décision de la section 6 par une forêt aléatoire "
        "(`RandomForestClassifier`, un ensemble d'arbres) et comparez l'accuracy.",
        "from sklearn.ensemble import RandomForestClassifier\n"
        "rf = RandomForestClassifier(n_estimators=100, random_state=0)\n"
        "rf.fit(X_train, y_train)\n"
        "from sklearn.metrics import accuracy_score\n"
        "print('Accuracy RF :', round(accuracy_score(y_test, rf.predict(X_test)), 3))"),
    a_retenir([
        "Le ML **apprend des régularités à partir d'exemples** au lieu de règles écrites à la main ; il amplifie l'expertise sur les gros volumes.",
        "Vocabulaire : **features** (X), **cible** (y), **fit** (apprendre). Deux familles : **classification** (catégorie) et **régression** (nombre).",
        "**Train/test** est non négociable : on évalue sur des données jamais vues, sinon **surapprentissage**.",
        "La performance dépend **d'abord des features** : en compta, le **libellé** est souvent l'info la plus discriminante (vectorisation de texte).",
        "L'**accuracy** mesure la classification ; un score modeste est une leçon sur les features, pas forcément un mauvais algorithme.",
    ]),
    md("➡️ **Module suivant : le machine learning non supervisé — apprendre sans étiquettes.**"),
])

# ===========================================================================
# MODULE 09 — ML non supervise
# ===========================================================================
build("09_ml_non_supervise.ipynb", "ML non supervise", [
    header("09", "Machine Learning non supervise : clustering et detection d'anomalies", "2 h",
        ["Comprendre l'apprentissage non supervise et sa difference avec le supervise",
         "Segmenter des comptes/tiers par clustering (K-Means)",
         "Comprendre pourquoi normaliser les donnees est indispensable",
         "Detecter automatiquement les ecritures anormales (Isolation Forest)",
         "Prioriser une revue grace a un score d'anomalie"],
        "Modules 03-08."),
    md("""
## 1. Apprendre sans professeur

Au module 08, chaque exemple venait avec sa **réponse** (la catégorie, le montant). Mais
dans la vraie vie, on a rarement des milliers d'écritures déjà étiquetées « fraude / pas
fraude ». Que faire quand **personne n'a fourni les réponses** ?

C'est le domaine du **non supervisé** : le programme explore les données **sans étiquettes**
et y découvre seul une **structure**. Pas de professeur, pas de corrigé — juste les données
et leur géométrie. Deux usages sont décisifs en audit et en comptabilité :

1. **Le clustering** (segmentation) : regrouper ce qui se ressemble. *« Mes fournisseurs
   se répartissent-ils en familles naturelles ? »* Sans qu'on ait défini les familles à
   l'avance.
2. **La détection d'anomalies** : isoler ce qui sort du lot. *« Quelles écritures sont
   atypiques au point de mériter un examen ? »* C'est l'outil rêvé pour cibler une revue
   ou traquer une fraude, sans avoir besoin d'exemples de fraudes passées.

Conceptuellement, ces algorithmes raisonnent en termes de **distance** : deux écritures
« proches » (montants et caractéristiques similaires) se ressemblent ; une écriture
« loin » de toutes les autres est suspecte.
"""),
    code(FEC_GENERATOR),
    md("""
## 2. Construire un profil par compte

Pour faire travailler un algorithme, il faut décrire chaque objet par des **features
numériques**. Profilons chaque compte d'achat par trois indicateurs : le **montant total**
engagé, le **nombre** d'écritures, le **montant moyen**. Ces trois nombres résument le
« comportement » du compte.
"""),
    code("""
import numpy as np
achats = fec[(fec.JournalCode == "AC") & (fec.Debit > 0)]
profil = (achats.groupby("CompteNum")
          .agg(total=("Debit", "sum"), nb=("Debit", "count"), moyen=("Debit", "mean"))
          .reset_index())
profil.round(2)
"""),
    md("""
## 3. Normaliser : l'étape qu'on oublie à ses dépens

Avant tout calcul de distance, une précaution **indispensable**. Nos trois features sont
sur des **échelles incomparables** : un total se compte en dizaines de milliers, un nombre
d'écritures en dizaines. Si on les laisse telles quelles, le « total » écrasera tout — sa
simple magnitude dominera la notion de distance, et le nombre d'écritures ne pèsera plus
rien.

La **normalisation** (`StandardScaler`) remet chaque feature sur une échelle commune
(moyenne 0, écart-type 1), pour qu'elles **pèsent équitablement**. C'est une étape de
préparation aussi systématique que l'encodage du module 08. L'oublier fausse silencieusement
tout clustering.
"""),
    code("""
from sklearn.preprocessing import StandardScaler

X = profil[["total", "nb", "moyen"]]
X_normalise = StandardScaler().fit_transform(X)   # chaque colonne : moyenne 0, ecart-type 1
print("Avant normalisation (extrait) :\\n", X.head(3).values.round(0))
print("\\nApres normalisation (extrait) :\\n", X_normalise[:3].round(2))
"""),
    md("""
## 4. K-Means : regrouper en familles

**K-Means** partitionne les objets en `k` groupes (clusters), en rapprochant chaque objet
du « centre » le plus proche. On choisit `k` (ici 3 familles), l'algorithme affecte chaque
compte à un cluster. C'est de la segmentation automatique : il découvre, par exemple, les
« gros postes récurrents », les « postes ponctuels », les « petites dépenses fréquentes »
— sans qu'on les ait nommés.
"""),
    code("""
from sklearn.cluster import KMeans

km = KMeans(n_clusters=3, n_init=10, random_state=0)
profil["Cluster"] = km.fit_predict(X_normalise)
profil.sort_values("Cluster").round(2)
"""),
    code("""
import matplotlib.pyplot as plt
plt.figure(figsize=(9, 5))
sc = plt.scatter(profil["nb"], profil["moyen"], c=profil["Cluster"], cmap="viridis", s=150)
for _, r in profil.iterrows():
    plt.annotate(r["CompteNum"], (r["nb"], r["moyen"]), fontsize=8)
plt.xlabel("Nombre d'ecritures"); plt.ylabel("Montant moyen")
plt.title("Segmentation des comptes d'achat (K-Means)")
plt.colorbar(sc, label="Cluster"); plt.show()
"""),
    md("""
Le nuage de points colorés par cluster **rend visible** la segmentation : des comptes
proches partagent une couleur. En mission, cette vue oriente vite l'attention — un compte
isolé dans son coin, ou changeant de cluster d'un exercice à l'autre, mérite un regard.
"""),
    md("""
## 5. Isolation Forest : le détecteur d'anomalies

Voici l'outil le plus directement opérationnel du book pour la revue et la lutte
anti-fraude. **Isolation Forest** repose sur une intuition élégante : une donnée
**anormale est facile à isoler** du reste. L'algorithme « découpe » l'espace au hasard ;
un point atypique se retrouve séparé en peu de découpes, un point banal en demande
beaucoup. Le nombre de découpes nécessaires devient un **score d'anomalie**.

L'avantage décisif pour vous : **aucune étiquette requise**. Pas besoin d'exemples de
fraudes passées. On le lance sur le FEC, il fait remonter les écritures les plus
inhabituelles. Le paramètre `contamination` indique la proportion attendue d'anomalies
(ici 2 %).
"""),
    code("""
from sklearn.ensemble import IsolationForest

ecr = fec[fec.Debit > 0].copy()
ecr["EcritureDate"] = pd.to_datetime(ecr["EcritureDate"])
ecr["jour_semaine"] = ecr["EcritureDate"].dt.dayofweek
features = ecr[["Debit", "jour_semaine"]]

iso = IsolationForest(contamination=0.02, random_state=0)
ecr["anomalie"] = iso.fit_predict(features)        # -1 = anomalie, 1 = normal

anomalies = ecr[ecr["anomalie"] == -1].sort_values("Debit", ascending=False)
print("Ecritures signalees comme anormales :", len(anomalies))
anomalies[["EcritureDate", "EcritureNum", "CompteLib", "Debit", "jour_semaine"]].head(10)
"""),
    md("""
## 6. Le score d'anomalie : prioriser intelligemment

`fit_predict` donne un verdict binaire (anomalie ou non). Mais en revue, le temps est
limité : on veut **prioriser**. La méthode `decision_function` fournit un **score continu** —
plus il est **bas**, plus l'écriture est atypique. On trie donc par score croissant pour
traiter d'abord les cas les plus suspects. C'est le passage d'un « oui/non » à une **file
de priorité de revue**.
"""),
    code("""
ecr["score_anomalie"] = iso.decision_function(features).round(3)
top_suspects = ecr.sort_values("score_anomalie").head(10)
top_suspects[["EcritureDate", "EcritureNum", "CompteLib", "Debit", "score_anomalie"]]
"""),
    md("""
> 🎓 *Supervisé ou non supervisé pour détecter la fraude ?* Si vous **disposez d'un
> historique étiqueté** de fraudes avérées, le supervisé (module 08) apprend à les
> reconnaître. Si vous **n'avez pas d'étiquettes** — le cas le plus courant — le non
> supervisé fait remonter l'inhabituel sans rien présupposer. Les deux approches sont
> complémentaires : Isolation Forest pour explorer, classifieur pour industrialiser une
> fois des cas confirmés.
"""),
    exercice(
        "Relancez l'Isolation Forest en ajoutant le **mois** comme feature. Le nombre "
        "d'écritures signalées change-t-il ? Pourquoi ?",
        "ecr['mois'] = ecr['EcritureDate'].dt.month\n"
        "features2 = ecr[['Debit', 'jour_semaine', 'mois']]\n"
        "iso2 = IsolationForest(contamination=0.02, random_state=0)\n"
        "ecr['anomalie2'] = iso2.fit_predict(features2)\n"
        "print('Anomalies avec le mois en plus :', int((ecr.anomalie2 == -1).sum()))\n"
        "# Ajouter une feature change la geometrie de l'espace, donc les points 'isoles'."),
    a_retenir([
        "Le **non supervisé** découvre une structure **sans étiquettes** ; il raisonne en **distances** entre objets.",
        "**Normaliser** (`StandardScaler`) avant tout clustering : sinon la feature de plus grande échelle écrase les autres.",
        "**K-Means** segmente en `k` familles automatiquement (fournisseurs, postes de charge).",
        "**Isolation Forest** détecte les anomalies sans exemples préalables : idéal pour cibler une revue / une fraude.",
        "`decision_function` donne un **score continu** pour **prioriser** la revue, au-delà du simple oui/non.",
    ]),
    md("➡️ **Module suivant : le projet final — tout assembler en une boîte à outils.**"),
])

# ===========================================================================
# MODULE 10 — Projet final / boite a outils
# ===========================================================================
build("10_projet_boite_a_outils.ipynb", "Projet - Boite a outils", [
    header("10", "Projet final : votre boite a outils d'audit integree", "2 h",
        ["Assembler les briques des dix modules en un outil coherent",
         "Concevoir une classe d'audit reutilisable d'une mission a l'autre",
         "Brancher l'outil sur vos propres fichiers (FEC, balance)",
         "Generer un rapport de synthese exportable vers Excel"],
        "Tous les modules precedents. C'est la synthese."),
    md("""
## 1. De l'apprentissage à l'outil

Vous avez parcouru tout le chemin : les bases du langage, le calcul numérique, la
manipulation de données, la visualisation, les contrôles de revue, la TVA, et le machine
learning. Ce module final n'apporte pas de nouvelle notion : il **assemble** tout ce que
vous savez en un **outil unique, propre et réutilisable**.

L'objectif est concret : une **classe Python** — appelons-la `AuditFEC` — dans laquelle on
range, comme dans une trousse, tous vos contrôles. On la « branche » sur un FEC, et chaque
contrôle devient une simple commande : `audit.balance()`, `audit.doublons()`,
`audit.anomalies()`, `audit.synthese()`.

> 📌 *Pourquoi une « classe » ?* Une classe regroupe des **données** (le FEC) et les
> **traitements** qui s'y appliquent (les contrôles), dans un seul objet cohérent. C'est
> exactement l'idée d'un outil de mission : la donnée et les contrôles voyagent ensemble.
> Vous n'avez pas besoin de maîtriser la programmation objet pour l'utiliser — juste de
> comprendre la logique : `audit = AuditFEC(mon_fec)` crée l'outil, puis `audit.xxx()`
> lance un contrôle.
"""),
    code(FEC_GENERATOR),
    md("""
## 2. Charger VOS données réelles (mode d'emploi)

Tout au long du book, on a travaillé sur un FEC simulé pour s'entraîner sans risque. Pour
passer à vos vrais dossiers, **une seule ligne change** : la source. Le reste de l'outil
fonctionne à l'identique.

```python
# --- Un vrai FEC au format DGFiP (separateur tabulation, encodage latin-1) ---
fec = pd.read_csv("mon_fichier_FEC.txt", sep="\\t", encoding="latin-1",
                  dtype={"CompteNum": str})

# --- Un export Excel (balance, grand livre) ---
fec = pd.read_excel("balance.xlsx", dtype={"CompteNum": str})

# --- Un CSV avec separateur point-virgule (export francais classique) ---
fec = pd.read_csv("export.csv", sep=";", dtype={"CompteNum": str})
```

> ⚠️ Gardez toujours `dtype={"CompteNum": str}` (et idem pour les autres identifiants) :
> c'est la garantie, vue au module 01, que les **zéros de tête sont préservés**. Adaptez
> simplement les noms de colonnes de l'outil aux intitulés réels de votre export.
"""),
    md("""
## 3. La boîte à outils : la classe `AuditFEC`

Voici l'outil complet. Chaque méthode est un contrôle issu d'un module précédent — vous
reconnaîtrez l'équilibre (module 03), les doublons et Benford (module 06), les anomalies
(module 09), la TVA (module 07). Lisez-la comme une **récapitulation** : tout ce que vous
avez appris est là, organisé.
"""),
    code("""
import numpy as np
import pandas as pd

class AuditFEC:
    \"\"\"Boite a outils d'audit d'un FEC. Usage : audit = AuditFEC(fec) puis audit.synthese().\"\"\"

    def __init__(self, fec):
        self.fec = fec.copy()
        self.fec["EcritureDate"] = pd.to_datetime(self.fec["EcritureDate"])

    # --- Module 03 : equilibre et balance ---
    def equilibre(self):
        return round(self.fec.Debit.sum() - self.fec.Credit.sum(), 2)

    def balance(self):
        b = (self.fec.groupby(["CompteNum", "CompteLib"])
             .agg(Debit=("Debit", "sum"), Credit=("Credit", "sum")).reset_index())
        b["Solde"] = (b.Debit - b.Credit).round(2)
        return b

    # --- Module 06 : doublons, week-end, Benford ---
    def doublons(self):
        d = self.fec[self.fec.Debit > 0]
        return d[d.duplicated(["EcritureDate", "CompteNum", "Debit"], keep=False)]

    def ecritures_weekend(self):
        return self.fec[self.fec.EcritureDate.dt.dayofweek >= 5]

    def benford(self):
        m = self.fec.loc[self.fec.Debit > 0, "Debit"]
        p = m.astype(str).str.replace(".", "", regex=False).str.lstrip("0").str[0]
        p = p[p.str.isdigit()].astype(int)
        obs = p.value_counts(normalize=True).sort_index().reindex(range(1, 10), fill_value=0)
        att = np.log10(1 + 1 / np.arange(1, 10))
        return pd.DataFrame({"Observe_%": (obs.values * 100).round(1),
                             "Benford_%": (att * 100).round(1)}, index=range(1, 10))

    # --- Module 07 : TVA ---
    def tva(self):
        col = self.fec.loc[self.fec.CompteNum == "445710", "Credit"].sum()
        ded = self.fec.loc[self.fec.CompteNum == "445660", "Debit"].sum()
        return {"collectee": round(col, 2), "deductible": round(ded, 2),
                "a_decaisser": round(col - ded, 2)}

    # --- Module 09 : detection d'anomalies ---
    def anomalies(self, contamination=0.02):
        from sklearn.ensemble import IsolationForest
        e = self.fec[self.fec.Debit > 0].copy()
        e["js"] = e.EcritureDate.dt.dayofweek
        iso = IsolationForest(contamination=contamination, random_state=0)
        e["flag"] = iso.fit_predict(e[["Debit", "js"]])
        return e[e.flag == -1].sort_values("Debit", ascending=False)

    # --- Synthese generale ---
    def synthese(self):
        t = self.tva()
        return pd.Series({
            "Lignes": len(self.fec),
            "Equilibre D-C": self.equilibre(),
            "Doublons potentiels": len(self.doublons()),
            "Ecritures week-end": int(self.ecritures_weekend().EcritureNum.nunique()),
            "Anomalies (IsolationForest)": len(self.anomalies()),
            "TVA collectee": t["collectee"],
            "TVA deductible": t["deductible"],
            "TVA a decaisser": t["a_decaisser"],
        }, name="Synthese d'audit")

# On instancie l'outil sur notre FEC et on lance la synthese
audit = AuditFEC(fec)
audit.synthese()
"""),
    md("""
En une commande, `audit.synthese()` a exécuté huit contrôles. Chacun reste accessible
individuellement pour creuser : voyons-en deux.
"""),
    code("""
# Le controle Benford, en graphique
import matplotlib.pyplot as plt
b = audit.benford()
b.plot(kind="bar", figsize=(10, 4), title="Controle Benford", color=["#1565C0", "#FB8C00"])
plt.xlabel("Premier chiffre"); plt.ylabel("%"); plt.tight_layout(); plt.show()
b
"""),
    code("""
# Les 5 ecritures les plus suspectes
audit.anomalies().head(5)[["EcritureDate", "EcritureNum", "CompteLib", "Debit"]]
"""),
    md("""
## 4. Exporter le rapport vers Excel

Pour le dossier de travail, on exporte tout dans un classeur Excel **multi-onglets** —
synthèse, balance, doublons, anomalies. C'est le livrable final, prêt à archiver ou à
transmettre.
"""),
    code("""
with pd.ExcelWriter("rapport_audit.xlsx") as xl:
    audit.synthese().to_frame().to_excel(xl, sheet_name="Synthese")
    audit.balance().to_excel(xl, sheet_name="Balance", index=False)
    audit.doublons().to_excel(xl, sheet_name="Doublons", index=False)
    audit.anomalies().to_excel(xl, sheet_name="Anomalies", index=False)
    audit.benford().to_excel(xl, sheet_name="Benford")
print("Rapport genere : rapport_audit.xlsx (5 onglets)")
"""),
    md("""
## 5. 🎓 Félicitations — et la suite

Vous disposez d'une chaîne complète et reproductible : **charger → contrôler → détecter →
visualiser → exporter**. Le tout en Python, traçable, auditable, et rejouable sur
n'importe quel dossier en quelques secondes.

### Étendre votre boîte à outils
Cette classe est un **socle**, pas une fin. Pistes pour vos missions réelles :
- ajouter vos contrôles métier propres : **lettrage** clients/fournisseurs, soldes des
  **comptes d'attente** (471, 472) qui doivent revenir à zéro, contrôle des comptes
  d'**immobilisations** vs tableau d'amortissement ;
- enrichir la détection d'anomalies avec le **libellé** (classification de texte, module 08) ;
- automatiser l'exécution **mensuelle** pour une revue continue plutôt que ponctuelle ;
- brancher les sorties sur un **tableau de bord** partagé.

Vous n'apprenez plus Python : vous l'**utilisez** pour faire votre métier mieux, plus
vite, et plus sûrement. C'était tout l'objet de ce book.

*Bon code, et bonnes missions !*
"""),
    a_retenir([
        "Une **classe** réunit la donnée (le FEC) et ses contrôles en un outil cohérent et réutilisable.",
        "Passer aux vraies données ne change qu'**une ligne** (la source) ; toujours `dtype={\"CompteNum\": str}`.",
        "La méthode `synthese()` orchestre tous les contrôles des modules précédents en une commande.",
        "Export Excel **multi-onglets** = livrable de dossier de travail prêt à archiver.",
        "Le socle s'étend : lettrage, comptes d'attente, classification de libellés, exécution mensuelle.",
    ]),
])

print("Modules 09-10 generes. TOUS LES NOTEBOOKS ETOFFES SONT PRETS.")
