"""
🤖 Notebook 2: Test NER & Classification
=========================================
Test et évaluation des modèles NLP (NER + Classification)
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Fix for Windows Unicode printing
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from src.nlp_engine import NLPEngine
from collections import Counter
import time

# Configuration
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

print("="*70)
print("🤖 TEST NER & CLASSIFICATION")
print("="*70)

# 1. INITIALISATION
print("\n1️⃣ Initialisation du NLP Engine...")
nlp = NLPEngine()
print("   ✅ NLP Engine initialisé")

# 2. CHARGEMENT DES DONNÉES
print("\n2️⃣ Chargement des données...")
df = pd.read_csv("data/cybersecurity_data.csv")
print(f"   ✅ {len(df)} entrées chargées")

# 3. TEST DE CLASSIFICATION
print("\n3️⃣ Test de Classification sur échantillon...")
sample_size = 100
sample = df['user'].fillna('').head(sample_size)

classifications = []
classification_times = []

print(f"   Classification de {sample_size} incidents...")
for i, text in enumerate(sample):
    if i % 20 == 0:
        print(f"   Progression: {i}/{sample_size}")
    
    start = time.time()
    result = nlp.classify_incident(text)
    classification_times.append(time.time() - start)
    classifications.append(result)

print(f"   ✅ Classification terminée")
print(f"   Temps moyen par classification: {sum(classification_times)/len(classification_times):.3f}s")

# 4. ANALYSE DES RÉSULTATS DE CLASSIFICATION
print("\n4️⃣ Analyse des résultats de classification:")
labels = [c['label'] for c in classifications]
scores = [c['score'] for c in classifications]

label_counts = Counter(labels)
print("\n   Distribution des catégories:")
for label, count in label_counts.most_common():
    print(f"   - {label}: {count} ({count/len(labels)*100:.1f}%)")

print(f"\n   Score de confiance moyen: {sum(scores)/len(scores):.2%}")
print(f"   Score minimum: {min(scores):.2%}")
print(f"   Score maximum: {max(scores):.2%}")

# 5. VISUALISATION CLASSIFICATION
print("\n5️⃣ Génération des visualisations de classification...")

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Distribution des catégories
categories, counts = zip(*label_counts.most_common())
axes[0].bar(range(len(categories)), counts, color='steelblue', edgecolor='black')
axes[0].set_xticks(range(len(categories)))
axes[0].set_xticklabels(categories, rotation=45, ha='right')
axes[0].set_ylabel("Nombre d'incidents")
axes[0].set_title("Distribution des Catégories d'Incidents", fontweight='bold')
axes[0].grid(axis='y', alpha=0.3)

# Distribution des scores de confiance
axes[1].hist(scores, bins=20, color='lightcoral', edgecolor='black', alpha=0.7)
axes[1].set_xlabel("Score de confiance")
axes[1].set_ylabel("Fréquence")
axes[1].set_title("Distribution des Scores de Confiance", fontweight='bold')
axes[1].axvline(sum(scores)/len(scores), color='red', linestyle='--', 
                label=f'Moyenne: {sum(scores)/len(scores):.2%}')
axes[1].legend()

plt.tight_layout()
plt.savefig("data/02_classification_results.png", dpi=150, bbox_inches='tight')
print("   ✅ Sauvegardé: data/02_classification_results.png")

# 6. TEST D'EXTRACTION D'ENTITÉS (NER)
print("\n6️⃣ Test d'extraction d'entités (NER)...")
ner_sample_size = 50
ner_sample = df['user'].fillna('').head(ner_sample_size)

all_entities = []
entity_types = []
ner_times = []

print(f"   Extraction sur {ner_sample_size} textes...")
for i, text in enumerate(ner_sample):
    if i % 10 == 0:
        print(f"   Progression: {i}/{ner_sample_size}")
    
    start = time.time()
    entities = nlp.extract_entities(text)
    ner_times.append(time.time() - start)
    
    all_entities.extend(entities)
    entity_types.extend([e['entity_group'] for e in entities])

print(f"   ✅ Extraction terminée")
print(f"   Temps moyen par extraction: {sum(ner_times)/len(ner_times):.3f}s")
print(f"   Total d'entités extraites: {len(all_entities)}")

# 7. ANALYSE DES ENTITÉS
print("\n7️⃣ Analyse des entités extraites:")
entity_type_counts = Counter(entity_types)
print("\n   Distribution des types d'entités:")
for entity_type, count in entity_type_counts.most_common():
    print(f"   - {entity_type}: {count} ({count/len(entity_types)*100:.1f}%)")

# Exemples d'entités
print("\n   Exemples d'entités extraites:")
for entity in all_entities[:10]:
    print(f"   - {entity['word']} ({entity['entity_group']}) - Score: {entity['score']:.2f}")

# 8. VISUALISATION NER
print("\n8️⃣ Génération des visualisations NER...")

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Distribution des types d'entités
if entity_type_counts:
    types, counts = zip(*entity_type_counts.most_common())
    axes[0].bar(types, counts, color='lightgreen', edgecolor='black')
    axes[0].set_ylabel("Nombre d'entités")
    axes[0].set_title("Distribution des Types d'Entités", fontweight='bold')
    axes[0].grid(axis='y', alpha=0.3)

# Scores de confiance des entités
entity_scores = [e['score'] for e in all_entities]
if entity_scores:
    axes[1].hist(entity_scores, bins=20, color='lightyellow', edgecolor='black', alpha=0.7)
    axes[1].set_xlabel("Score de confiance")
    axes[1].set_ylabel("Fréquence")
    axes[1].set_title("Distribution des Scores NER", fontweight='bold')
    axes[1].axvline(sum(entity_scores)/len(entity_scores), color='red', linestyle='--',
                    label=f'Moyenne: {sum(entity_scores)/len(entity_scores):.2f}')
    axes[1].legend()

plt.tight_layout()
plt.savefig("data/02_ner_results.png", dpi=150, bbox_inches='tight')
print("   ✅ Sauvegardé: data/02_ner_results.png")

# 9. EXEMPLES CONCRETS
print("\n9️⃣ Exemples concrets d'analyse:")
test_texts = [
    "The attacker used WannaCry ransomware to exploit the SMB vulnerability in Windows systems.",
    "Phishing emails targeting Microsoft Office users were detected.",
    "SQL injection attack on the database server at 192.168.1.100."
]

for i, text in enumerate(test_texts, 1):
    print(f"\n   Exemple {i}:")
    print(f"   Texte: {text}")
    
    # Classification
    cls = nlp.classify_incident(text)
    print(f"   Classification: {cls['label']} ({cls['score']:.2%})")
    
    # NER
    entities = nlp.extract_entities(text)
    if entities:
        entities_str = ', '.join([f"{e['word']} ({e['entity_group']})" for e in entities])
        print(f"   Entités: {entities_str}")
    else:
        print("   Entités: Aucune détectée")

# 10. SAUVEGARDE DES RÉSULTATS
print("\n🔟 Sauvegarde des résultats...")
results = {
    'classification': {
        'sample_size': sample_size,
        'distribution': dict(label_counts),
        'avg_confidence': sum(scores)/len(scores),
        'avg_time': sum(classification_times)/len(classification_times)
    },
    'ner': {
        'sample_size': ner_sample_size,
        'total_entities': len(all_entities),
        'entity_types': dict(entity_type_counts),
        'avg_time': sum(ner_times)/len(ner_times) if ner_times else 0
    }
}

import json
with open("data/02_nlp_results.json", "w") as f:
    json.dump(results, f, indent=2)
print("   ✅ Sauvegardé: data/02_nlp_results.json")

print("\n" + "="*70)
print("✅ TEST NER & CLASSIFICATION TERMINÉ")
print("="*70)
print("\n📁 Fichiers générés:")
print("   - data/02_classification_results.png")
print("   - data/02_ner_results.png")
print("   - data/02_nlp_results.json")
