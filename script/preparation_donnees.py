"""
Préparation des données - Superstore Sales
Projet : Dashboard interactif de performance commerciale
Auteur : Hicham Boumzgou
"""

import pandas as pd
import os

# ============================================================
# 1. CHARGEMENT DES DONNÉES
# ============================================================
print("=" * 60)
print("ÉTAPE 1 : Chargement des données")
print("=" * 60)

# Chemin vers le CSV (adapte selon ton arborescence)
chemin_csv = "data/Sample - Superstore.csv"

# Le CSV Superstore est souvent encodé en 'latin-1' ou 'cp1252'
# On essaie plusieurs encodages
try:
    df = pd.read_csv(chemin_csv, encoding='latin-1')
except:
    df = pd.read_csv(chemin_csv, encoding='cp1252')

print(f"✓ Dataset chargé : {df.shape[0]} lignes, {df.shape[1]} colonnes")
print(f"✓ Colonnes : {list(df.columns)}")

# ============================================================
# 2. EXPLORATION RAPIDE
# ============================================================
print("\n" + "=" * 60)
print("ÉTAPE 2 : Exploration rapide")
print("=" * 60)

print("\nAperçu :")
print(df.head())

print("\nTypes de données :")
print(df.dtypes)

print("\nValeurs manquantes par colonne :")
print(df.isnull().sum())

print(f"\nDoublons : {df.duplicated().sum()}")

# ============================================================
# 3. NETTOYAGE
# ============================================================
print("\n" + "=" * 60)
print("ÉTAPE 3 : Nettoyage")
print("=" * 60)

# Conversion des dates
df['Order Date'] = pd.to_datetime(df['Order Date'], format='%m/%d/%Y', errors='coerce')
df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='%m/%d/%Y', errors='coerce')
print("✓ Dates converties")

# Suppression des colonnes inutiles (Row ID, Country inutile si toutes US)
colonnes_a_supprimer = ['Row ID']
if 'Country' in df.columns and df['Country'].nunique() == 1:
    colonnes_a_supprimer.append('Country')
df = df.drop(columns=colonnes_a_supprimer, errors='ignore')
print(f"✓ Colonnes supprimées : {colonnes_a_supprimer}")

# ============================================================
# 4. CRÉATION DE FEATURES POUR LE DASHBOARD
# ============================================================
print("\n" + "=" * 60)
print("ÉTAPE 4 : Création de features calculées")
print("=" * 60)

# Délai de livraison (pour un futur KPI opérationnel)
df['Delai_Livraison_Jours'] = (df['Ship Date'] - df['Order Date']).dt.days

# Marge unitaire
df['Marge_Unitaire'] = df['Profit'] / df['Quantity']

# Marge %
df['Marge_Pct'] = (df['Profit'] / df['Sales']) * 100

# Année, mois, trimestre (utiles pour Power BI)
df['Annee'] = df['Order Date'].dt.year
df['Mois'] = df['Order Date'].dt.month
df['Trimestre'] = df['Order Date'].dt.quarter
df['Annee_Mois'] = df['Order Date'].dt.to_period('M').astype(str)

print("✓ Features ajoutées : Delai_Livraison_Jours, Marge_Unitaire, Marge_Pct, Annee, Mois, Trimestre, Annee_Mois")

# ============================================================
# 5. PREMIÈRES STATISTIQUES (à retenir pour le PowerPoint)
# ============================================================
print("\n" + "=" * 60)
print("ÉTAPE 5 : KPIs business clés")
print("=" * 60)

ca_total = df['Sales'].sum()
profit_total = df['Profit'].sum()
marge_globale = (profit_total / ca_total) * 100
nb_commandes = df['Order ID'].nunique()
nb_clients = df['Customer ID'].nunique()

print(f"Chiffre d'affaires total : ${ca_total:,.2f}")
print(f"Profit total : ${profit_total:,.2f}")
print(f"Marge globale : {marge_globale:.2f}%")
print(f"Nombre de commandes uniques : {nb_commandes}")
print(f"Nombre de clients uniques : {nb_clients}")
print(f"Panier moyen : ${ca_total/nb_commandes:,.2f}")

# Top 5 catégories par CA
print("\nTop 5 Sous-catégories par CA :")
print(df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False).head(5))

# Top 5 régions
print("\nCA par région :")
print(df.groupby('Region')['Sales'].sum().sort_values(ascending=False))

# ============================================================
# 6. EXPORT DU CSV NETTOYÉ POUR POWER BI
# ============================================================
print("\n" + "=" * 60)
print("ÉTAPE 6 : Export pour Power BI")
print("=" * 60)

os.makedirs("../data", exist_ok=True)
chemin_sortie = "data/superstore_clean.csv"
df.to_csv(chemin_sortie, index=False, encoding='utf-8-sig')
print(f"✓ Fichier exporté : {chemin_sortie}")
print(f"✓ {len(df)} lignes prêtes pour Power BI")

print("\n" + "=" * 60)
print("✅ PRÉPARATION TERMINÉE")
print("=" * 60)