# 📘 Book Python pour Comptables

Parcours data orienté comptabilité (style Jedha) : des bases de Python jusqu'au
machine learning supervisé et non supervisé, appliqué à des cas concrets —
FEC, revue de cycle, comptabilité générale, fiscalité, TVA.

## 🎯 Public

Responsables comptables, auditeurs et collaborateurs qui veulent faire de Python
une **boîte à outils de mission** : contrôles automatisés, détection d'anomalies,
rapprochements, tableaux de bord.

## 📚 Parcours (11 modules)

| # | Notebook | Thème |
|---|----------|-------|
| 00 | `00_prise_en_main.ipynb` | Colab, Jupyter, premier code |
| 01 | `01_python_essentiels.ipynb` | Variables, conditions, boucles, fonctions |
| 02 | `02_numpy.ipynb` | Calcul numérique, amortissements, VAN |
| 03 | `03_pandas_fec.ipynb` | FEC, grand livre, balance |
| 04 | `04_pandas_nettoyage.ipynb` | Nettoyage, jointures, tableaux croisés |
| 05 | `05_visualisation.ipynb` | Matplotlib & Seaborn, dashboards |
| 06 | `06_revue_de_cycle.ipynb` | Contrôles automatisés, loi de Benford |
| 07 | `07_tva_fiscalite.ipynb` | Cohérence TVA, rapprochement type CA3 |
| 08 | `08_ml_supervise.ipynb` | Classer des écritures, prédiction |
| 09 | `09_ml_non_supervise.ipynb` | Clustering, détection d'anomalies / fraude |
| 10 | `10_projet_boite_a_outils.ipynb` | Boîte à outils d'audit intégrée |

## 🧰 Librairies

`numpy` · `pandas` · `matplotlib` · `seaborn` · `scikit-learn`

## 🚀 Démarrer

Les notebooks sont **auto-portants** : ils génèrent leur propre FEC synthétique,
aucune donnée externe n'est nécessaire pour s'entraîner.

### Sur Google Colab (recommandé, rien à installer)
1. Déposez le dossier `notebooks/` sur votre Google Drive.
2. Clic droit sur un `.ipynb` → *Ouvrir avec* → *Google Colaboratory*.
3. Exécutez les cellules avec `Maj + Entrée`.

### En local (Jupyter)
```bash
pip install -r requirements.txt
jupyter notebook
```

## 🔧 Régénérer les notebooks

```bash
python build_notebooks.py
```

## 🏦 Brancher sur vos vraies données

Dans le module 10, remplacez la génération du FEC par :
```python
# FEC format DGFiP (séparateur tabulation)
fec = pd.read_csv("mon_fec.txt", sep="\t", encoding="latin-1", dtype={"CompteNum": str})
```
> Gardez toujours `CompteNum` en texte (`dtype=str`) pour préserver les zéros initiaux.

---
*Contenu pédagogique — les données utilisées sont entièrement synthétiques.*
