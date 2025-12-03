"""
📊 Notebook 1: Exploration du Dataset Cybersecurity
====================================================
Analyse complète du dataset AlicanKiraz0/Cybersecurity-Dataset-v1
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from collections import Counter
import re

# Configuration
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

print("="*70)
print("📊 EXPLORATION DU DATASET CYBERSECURITY")
print("="*70)

# 1. CHARGEMENT DES DONNÉES
print("\n1️⃣ Chargement des données...")
df = pd.read_csv("data/cybersecurity_data.csv")
print(f"✅ Dataset chargé: {len(df)} entrées")

# 2. STRUCTURE DU DATASET
print("\n2️⃣ Structure du dataset:")
print(f"   Colonnes: {df.columns.tolist()}")
print(f"   Shape: {df.shape}")
print(f"\n   Types de données:")
print(df.dtypes)

# 3. VALEURS MANQUANTES
print("\n3️⃣ Analyse des valeurs manquantes:")
missing = df.isna().sum()
print(missing)
print(f"\n   Pourcentage de valeurs manquantes:")
print((missing / len(df) * 100).round(2))

# 4. STATISTIQUES TEXTUELLES
print("\n4️⃣ Statistiques textuelles:")
df['user_length'] = df['user'].fillna('').str.len()
df['assistant_length'] = df['assistant'].fillna('').str.len()
df['user_words'] = df['user'].fillna('').str.split().str.len()
df['assistant_words'] = df['assistant'].fillna('').str.split().str.len()

stats = pd.DataFrame({
    'Métrique': ['Questions (chars)', 'Réponses (chars)', 'Questions (mots)', 'Réponses (mots)'],
    'Moyenne': [
        df['user_length'].mean(),
        df['assistant_length'].mean(),
        df['user_words'].mean(),
        df['assistant_words'].mean()
    ],
    'Médiane': [
        df['user_length'].median(),
        df['assistant_length'].median(),
        df['user_words'].median(),
        df['assistant_words'].median()
    ],
    'Max': [
        df['user_length'].max(),
        df['assistant_length'].max(),
        df['user_words'].max(),
        df['assistant_words'].max()
    ]
})
print(stats.to_string(index=False))

# 5. MOTS-CLÉS CYBERSECURITY
print("\n5️⃣ Analyse des mots-clés cybersecurity:")
cyber_keywords = [
    'xss', 'sql injection', 'csrf', 'phishing', 'malware',
    'ransomware', 'ddos', 'vulnerability', 'exploit', 'cve',
    'attack', 'security', 'breach', 'threat', 'firewall'
]

keyword_counts = {}
for keyword in cyber_keywords:
    count = df['user'].fillna('').str.lower().str.contains(keyword).sum()
    if count > 0:
        keyword_counts[keyword] = count

print("\n   Top 10 mots-clés les plus fréquents:")
for keyword, count in sorted(keyword_counts.items(), key=lambda x: x[1], reverse=True)[:10]:
    print(f"   - {keyword}: {count} occurrences ({count/len(df)*100:.1f}%)")

# 6. VISUALISATIONS
print("\n6️⃣ Génération des visualisations...")

# Figure 1: Distribution des longueurs
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

axes[0, 0].hist(df['user_length'], bins=50, color='skyblue', edgecolor='black', alpha=0.7)
axes[0, 0].set_title("Distribution - Longueur des Questions (caractères)", fontsize=12, fontweight='bold')
axes[0, 0].set_xlabel("Nombre de caractères")
axes[0, 0].set_ylabel("Fréquence")
axes[0, 0].axvline(df['user_length'].mean(), color='red', linestyle='--', label=f'Moyenne: {df["user_length"].mean():.0f}')
axes[0, 0].legend()

axes[0, 1].hist(df['assistant_length'], bins=50, color='lightcoral', edgecolor='black', alpha=0.7)
axes[0, 1].set_title("Distribution - Longueur des Réponses (caractères)", fontsize=12, fontweight='bold')
axes[0, 1].set_xlabel("Nombre de caractères")
axes[0, 1].set_ylabel("Fréquence")
axes[0, 1].axvline(df['assistant_length'].mean(), color='red', linestyle='--', label=f'Moyenne: {df["assistant_length"].mean():.0f}')
axes[0, 1].legend()

axes[1, 0].hist(df['user_words'], bins=50, color='lightgreen', edgecolor='black', alpha=0.7)
axes[1, 0].set_title("Distribution - Nombre de Mots (Questions)", fontsize=12, fontweight='bold')
axes[1, 0].set_xlabel("Nombre de mots")
axes[1, 0].set_ylabel("Fréquence")

axes[1, 1].hist(df['assistant_words'], bins=50, color='lightyellow', edgecolor='black', alpha=0.7)
axes[1, 1].set_title("Distribution - Nombre de Mots (Réponses)", fontsize=12, fontweight='bold')
axes[1, 1].set_xlabel("Nombre de mots")
axes[1, 1].set_ylabel("Fréquence")

plt.tight_layout()
plt.savefig("data/01_dataset_distributions.png", dpi=150, bbox_inches='tight')
print("   ✅ Sauvegardé: data/01_dataset_distributions.png")

# Figure 2: Top mots-clés
fig, ax = plt.subplots(figsize=(12, 6))
top_keywords = sorted(keyword_counts.items(), key=lambda x: x[1], reverse=True)[:15]
keywords, counts = zip(*top_keywords)
bars = ax.barh(keywords, counts, color='steelblue', edgecolor='black')
ax.set_xlabel("Nombre d'occurrences", fontsize=12)
ax.set_title("Top 15 Mots-Clés Cybersecurity dans le Dataset", fontsize=14, fontweight='bold')
ax.invert_yaxis()

# Ajouter les valeurs sur les barres
for i, bar in enumerate(bars):
    width = bar.get_width()
    ax.text(width, bar.get_y() + bar.get_height()/2, 
            f' {int(width)}', ha='left', va='center', fontsize=10)

plt.tight_layout()
plt.savefig("data/01_keywords_frequency.png", dpi=150, bbox_inches='tight')
print("   ✅ Sauvegardé: data/01_keywords_frequency.png")

# 7. ÉCHANTILLONS
print("\n7️⃣ Échantillons du dataset:")
print("\n   Exemple 1:")
print(f"   Q: {df['user'].iloc[0][:200]}...")
print(f"   R: {df['assistant'].iloc[0][:200]}...")

print("\n   Exemple 2:")
print(f"   Q: {df['user'].iloc[10][:200]}...")
print(f"   R: {df['assistant'].iloc[10][:200]}...")

# 8. SAUVEGARDE DES STATISTIQUES
print("\n8️⃣ Sauvegarde des statistiques...")
stats_summary = {
    'total_entries': int(len(df)),
    'avg_question_length': float(df['user_length'].mean()),
    'avg_answer_length': float(df['assistant_length'].mean()),
    'avg_question_words': float(df['user_words'].mean()),
    'avg_answer_words': float(df['assistant_words'].mean()),
    'top_keywords': {k: int(v) for k, v in sorted(keyword_counts.items(), key=lambda x: x[1], reverse=True)[:10]}
}

import json
with open("data/01_dataset_stats.json", "w") as f:
    json.dump(stats_summary, f, indent=2)
print("   ✅ Sauvegardé: data/01_dataset_stats.json")

print("\n" + "="*70)
print("✅ EXPLORATION TERMINÉE")
print("="*70)
print("\n📁 Fichiers générés:")
print("   - data/01_dataset_distributions.png")
print("   - data/01_keywords_frequency.png")
print("   - data/01_dataset_stats.json")
