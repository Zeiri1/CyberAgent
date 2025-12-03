"""
🧠 Notebook 4: Test du Système RAG (End-to-End)
================================================
Test complet du système Hybrid RAG avec Ollama
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import time
from src.rag_engine import RAGEngine
import matplotlib.pyplot as plt
import seaborn as sns

# Configuration
sns.set_style("whitegrid")

print("="*70)
print("🧠 TEST DU SYSTÈME RAG (END-TO-END)")
print("="*70)

# 1. INITIALISATION
print("\n1️⃣ Initialisation du RAG Engine...")
start_init = time.time()
rag = RAGEngine()
init_time = time.time() - start_init
print(f"   ✅ RAG Engine initialisé en {init_time:.2f}s")

# 2. QUESTIONS DE TEST
print("\n2️⃣ Préparation des questions de test...")
test_questions = [
    # Questions générales
    ("What is Phishing?", "Définition générale"),
    ("How to prevent ransomware attacks?", "Prévention"),
    ("What is XSS vulnerability?", "Vulnérabilité technique"),
    
    # Questions spécifiques
    ("What is SQL injection?", "Attaque base de données"),
    ("How does CSRF work?", "Mécanisme d'attaque"),
    ("What is the difference between malware and ransomware?", "Comparaison"),
    
    # Questions complexes
    ("What are the best practices for securing a web application?", "Best practices"),
    ("How to detect a DDoS attack?", "Détection"),
    ("What is the impact of a data breach?", "Impact"),
    
    # Questions sur des entités
    ("What vulnerabilities affect Windows systems?", "Système spécifique"),
]

print(f"   ✅ {len(test_questions)} questions préparées")

# 3. EXÉCUTION DES TESTS
print("\n3️⃣ Exécution des tests RAG...")
results = []

for i, (question, category) in enumerate(test_questions, 1):
    print(f"\n   Test {i}/{len(test_questions)}: {category}")
    print(f"   Q: {question}")
    
    # Mesurer le temps de réponse
    start = time.time()
    try:
        response = rag.query(question)
        response_time = time.time() - start
        
        print(f"   R: {response[:150]}...")
        print(f"   ⏱️  Temps de réponse: {response_time:.2f}s")
        
        results.append({
            'question': question,
            'category': category,
            'response': response,
            'response_time': response_time,
            'success': True
        })
    except Exception as e:
        response_time = time.time() - start
        print(f"   ❌ Erreur: {str(e)}")
        
        results.append({
            'question': question,
            'category': category,
            'response': None,
            'response_time': response_time,
            'success': False,
            'error': str(e)
        })

# 4. ANALYSE DES PERFORMANCES
print("\n4️⃣ Analyse des performances:")
successful = [r for r in results if r['success']]
failed = [r for r in results if not r['success']]

print(f"\n   Taux de succès: {len(successful)}/{len(results)} ({len(successful)/len(results)*100:.1f}%)")

if successful:
    response_times = [r['response_time'] for r in successful]
    print(f"   Temps de réponse moyen: {sum(response_times)/len(response_times):.2f}s")
    print(f"   Temps minimum: {min(response_times):.2f}s")
    print(f"   Temps maximum: {max(response_times):.2f}s")
    
    # Longueur des réponses
    response_lengths = [len(r['response']) for r in successful]
    print(f"\n   Longueur moyenne des réponses: {sum(response_lengths)/len(response_lengths):.0f} caractères")
    print(f"   Longueur minimum: {min(response_lengths)} caractères")
    print(f"   Longueur maximum: {max(response_lengths)} caractères")

if failed:
    print(f"\n   ⚠️  {len(failed)} questions ont échoué:")
    for r in failed:
        print(f"   - {r['question']}: {r.get('error', 'Unknown error')}")

# 5. ANALYSE PAR CATÉGORIE
print("\n5️⃣ Analyse par catégorie:")
categories = {}
for r in successful:
    cat = r['category']
    if cat not in categories:
        categories[cat] = []
    categories[cat].append(r['response_time'])

print("\n   Temps de réponse moyen par catégorie:")
for cat, times in sorted(categories.items(), key=lambda x: sum(x[1])/len(x[1])):
    avg_time = sum(times)/len(times)
    print(f"   - {cat}: {avg_time:.2f}s")

# 6. VISUALISATIONS
print("\n6️⃣ Génération des visualisations...")

if successful:
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Temps de réponse par question
    questions_short = [r['question'][:30] + "..." for r in successful]
    response_times = [r['response_time'] for r in successful]
    
    axes[0, 0].barh(range(len(questions_short)), response_times, color='steelblue', edgecolor='black')
    axes[0, 0].set_yticks(range(len(questions_short)))
    axes[0, 0].set_yticklabels(questions_short, fontsize=8)
    axes[0, 0].set_xlabel("Temps de réponse (s)")
    axes[0, 0].set_title("Temps de Réponse par Question", fontweight='bold')
    axes[0, 0].invert_yaxis()
    
    # Distribution des temps de réponse
    axes[0, 1].hist(response_times, bins=10, color='lightcoral', edgecolor='black', alpha=0.7)
    axes[0, 1].set_xlabel("Temps de réponse (s)")
    axes[0, 1].set_ylabel("Fréquence")
    axes[0, 1].set_title("Distribution des Temps de Réponse", fontweight='bold')
    axes[0, 1].axvline(sum(response_times)/len(response_times), color='red', linestyle='--',
                       label=f'Moyenne: {sum(response_times)/len(response_times):.2f}s')
    axes[0, 1].legend()
    
    # Longueur des réponses
    response_lengths = [len(r['response']) for r in successful]
    axes[1, 0].hist(response_lengths, bins=10, color='lightgreen', edgecolor='black', alpha=0.7)
    axes[1, 0].set_xlabel("Longueur (caractères)")
    axes[1, 0].set_ylabel("Fréquence")
    axes[1, 0].set_title("Distribution de la Longueur des Réponses", fontweight='bold')
    
    # Temps par catégorie
    if len(categories) > 1:
        cats, avg_times = zip(*[(cat, sum(times)/len(times)) for cat, times in categories.items()])
        axes[1, 1].bar(range(len(cats)), avg_times, color='lightyellow', edgecolor='black')
        axes[1, 1].set_xticks(range(len(cats)))
        axes[1, 1].set_xticklabels([c[:15] for c in cats], rotation=45, ha='right', fontsize=8)
        axes[1, 1].set_ylabel("Temps moyen (s)")
        axes[1, 1].set_title("Temps de Réponse Moyen par Catégorie", fontweight='bold')
    
    plt.tight_layout()
    plt.savefig("data/04_rag_performance.png", dpi=150, bbox_inches='tight')
    print("   ✅ Sauvegardé: data/04_rag_performance.png")

# 7. EXEMPLES DÉTAILLÉS
print("\n7️⃣ Exemples détaillés de réponses:")
for i, r in enumerate(successful[:3], 1):
    print(f"\n   Exemple {i}:")
    print(f"   Catégorie: {r['category']}")
    print(f"   Question: {r['question']}")
    print(f"   Réponse complète:")
    print(f"   {r['response']}")
    print(f"   Temps: {r['response_time']:.2f}s")
    print("   " + "-"*60)

# 8. SAUVEGARDE DES RÉSULTATS
print("\n8️⃣ Sauvegarde des résultats...")
import json

summary = {
    'total_questions': len(results),
    'successful': len(successful),
    'failed': len(failed),
    'success_rate': len(successful)/len(results)*100,
    'avg_response_time': sum([r['response_time'] for r in successful])/len(successful) if successful else 0,
    'avg_response_length': sum([len(r['response']) for r in successful])/len(successful) if successful else 0,
    'categories': {cat: sum(times)/len(times) for cat, times in categories.items()},
    'detailed_results': [
        {
            'question': r['question'],
            'category': r['category'],
            'response_preview': r['response'][:200] if r['success'] else None,
            'response_time': r['response_time'],
            'success': r['success']
        }
        for r in results
    ]
}

with open("data/04_rag_test_results.json", "w", encoding='utf-8') as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)
print("   ✅ Sauvegardé: data/04_rag_test_results.json")

print("\n" + "="*70)
print("✅ TEST DU SYSTÈME RAG TERMINÉ")
print("="*70)
print("\n📊 Résumé:")
print(f"   Taux de succès: {len(successful)}/{len(results)} ({len(successful)/len(results)*100:.1f}%)")
if successful:
    print(f"   Temps moyen: {sum([r['response_time'] for r in successful])/len(successful):.2f}s")
print("\n📁 Fichiers générés:")
print("   - data/04_rag_performance.png")
print("   - data/04_rag_test_results.json")
