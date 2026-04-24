# 📊 Dashboard Superstore — Performance commerciale

Dashboard interactif conçu pour le suivi en temps réel des indicateurs de performance commerciale (CA, marge, taux de fidélisation) à partir du dataset public **Superstore Sales**.

## 🎯 Objectifs

- Définir et mettre en place les **KPIs business** (chiffre d'affaires, marge, taux de fidélisation)
- Concevoir un **dashboard interactif** pour le suivi des performances
- Identifier des **axes d'optimisation** business à partir des données

## 🛠️ Stack technique

| Outil | Usage |
|---|---|
| **Python (Pandas)** | Préparation et nettoyage des données |
| **Power BI Desktop** | Construction du dashboard interactif |
| **DAX** | Mesures calculées (CA, Marge, Taux de fidélisation) |
| **PowerPoint** | Restitution stratégique |

## 📁 Structure du projet
dashboard-superstore/
├── scripts/
│   └── preparation_donnees.py     # Nettoyage + features engineering
├── data/
│   └── superstore_clean.csv       # Dataset nettoyé
├── dashboard/
│   └── dashboard-superstore.pbix  # Fichier Power BI
└── screenshots/
└── dashboard-global.png
## 📈 KPIs clés (mesures DAX)

```dax
Chiffre d'Affaires = SUM(superstore_clean[Sales])

Marge = DIVIDE(
    SUM(superstore_clean[Profit]),
    SUM(superstore_clean[Sales]),
    0
)

Taux de Conversion = 
VAR ClientsTotal = DISTINCTCOUNT(superstore_clean[Customer ID])
VAR ClientsRecurrents = 
    CALCULATE(
        DISTINCTCOUNT(superstore_clean[Customer ID]),
        FILTER(
            VALUES(superstore_clean[Customer ID]),
            CALCULATE(DISTINCTCOUNT(superstore_clean[Order ID])) >= 2
        )
    )
RETURN DIVIDE(ClientsRecurrents, ClientsTotal, 0)
```

## 📊 Aperçu du dashboard

![Dashboard Superstore](screenshots/dashboard-global.png)

## 🧠 Principaux insights

- **CA total** : 2,30 M$ sur 4 ans (2014–2017)
- **Marge globale** : 12,47 %
- **Taux de fidélisation** : 98,49 % (clients ayant ≥ 2 commandes)
- **Catégorie la plus rentable** : Technology (meilleure marge)
- **Région leader** : West (32 % du CA total)

## 🚀 Lancer le projet

```bash
# 1. Cloner le repo
git clone https://github.com/<ton-username>/dashboard-superstore.git

# 2. Installer les dépendances
pip install pandas

# 3. Lancer le script de préparation
python scripts/preparation_donnees.py

# 4. Ouvrir dashboard/dashboard-superstore.pbix avec Power BI Desktop
```

## 👤 Auteur

**Hicham Boumzgou** — Data Analyst en formation  
[LinkedIn](https://linkedin.com/in/ton-profil) · [GitHub](https://github.com/ton-username)