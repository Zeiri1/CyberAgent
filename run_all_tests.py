"""
🚀 Script Maître - Exécution Complète des Tests
================================================
Exécute tous les notebooks de test et génère un rapport final
"""

import subprocess
import time
import os
from datetime import datetime

print("="*70)
print("🚀 EXÉCUTION COMPLÈTE DES TESTS - CYBER GRAPH RAG")
print("="*70)
print(f"\nDate: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# Liste des notebooks à exécuter
notebooks = [
    ("01_dataset_exploration.py", "Exploration du Dataset"),
    ("02_nlp_testing.py", "Test NER & Classification"),
    ("03_graph_analysis.py", "Analyse du Knowledge Graph"),
    ("04_rag_testing.py", "Test du Système RAG")
]

results = []

# Exécuter chaque notebook
for i, (notebook, description) in enumerate(notebooks, 1):
    print(f"\n{'='*70}")
    print(f"📝 Test {i}/{len(notebooks)}: {description}")
    print(f"   Fichier: notebooks/{notebook}")
    print(f"{'='*70}\n")
    
    start_time = time.time()
    
    try:
        # Exécuter le notebook
        result = subprocess.run(
            ["python", f"notebooks/{notebook}"],
            capture_output=True,
            text=True,
            timeout=300  # 5 minutes max par notebook
        )
        
        execution_time = time.time() - start_time
        
        if result.returncode == 0:
            print(f"\n✅ {description} - SUCCÈS ({execution_time:.1f}s)")
            results.append({
                'notebook': notebook,
                'description': description,
                'status': 'SUCCESS',
                'time': execution_time,
                'output': result.stdout[-500:] if len(result.stdout) > 500 else result.stdout
            })
        else:
            print(f"\n❌ {description} - ÉCHEC ({execution_time:.1f}s)")
            print(f"Erreur: {result.stderr[-200:]}")
            results.append({
                'notebook': notebook,
                'description': description,
                'status': 'FAILED',
                'time': execution_time,
                'error': result.stderr[-500:]
            })
    
    except subprocess.TimeoutExpired:
        print(f"\n⏱️  {description} - TIMEOUT (>5min)")
        results.append({
            'notebook': notebook,
            'description': description,
            'status': 'TIMEOUT',
            'time': 300
        })
    
    except Exception as e:
        print(f"\n❌ {description} - ERREUR: {str(e)}")
        results.append({
            'notebook': notebook,
            'description': description,
            'status': 'ERROR',
            'error': str(e)
        })

# Résumé final
print("\n" + "="*70)
print("📊 RÉSUMÉ DES TESTS")
print("="*70)

success_count = sum(1 for r in results if r['status'] == 'SUCCESS')
total_time = sum(r.get('time', 0) for r in results)

print(f"\n✅ Tests réussis: {success_count}/{len(results)}")
print(f"⏱️  Temps total: {total_time:.1f}s ({total_time/60:.1f}min)")

print("\n📋 Détails:")
for r in results:
    status_icon = "✅" if r['status'] == 'SUCCESS' else "❌"
    print(f"   {status_icon} {r['description']}: {r['status']} ({r.get('time', 0):.1f}s)")

# Vérifier les fichiers générés
print("\n📁 Fichiers générés:")
data_files = [
    "01_dataset_distributions.png",
    "01_keywords_frequency.png",
    "01_dataset_stats.json",
    "02_classification_results.png",
    "02_ner_results.png",
    "02_nlp_results.json",
    "03_graph_statistics.png",
    "03_graph_visualization.png",
    "03_graph_metrics.json",
    "04_rag_performance.png",
    "04_rag_test_results.json"
]

for file in data_files:
    path = f"data/{file}"
    if os.path.exists(path):
        size = os.path.getsize(path) / 1024  # KB
        print(f"   ✅ {file} ({size:.1f} KB)")
    else:
        print(f"   ❌ {file} (manquant)")

# Sauvegarder le rapport
print("\n💾 Sauvegarde du rapport...")
import json

report = {
    'date': datetime.now().isoformat(),
    'total_tests': len(results),
    'successful': success_count,
    'failed': len(results) - success_count,
    'total_time': total_time,
    'results': results
}

with open("data/00_test_report.json", "w", encoding='utf-8') as f:
    json.dump(report, f, indent=2, ensure_ascii=False)

print("   ✅ Rapport sauvegardé: data/00_test_report.json")

# Générer un README
print("\n📄 Génération du README...")
readme_content = f"""# Résultats des Tests - Cyber Graph RAG

**Date**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Résumé

- **Tests réussis**: {success_count}/{len(results)}
- **Temps total**: {total_time:.1f}s ({total_time/60:.1f}min)

## Détails des Tests

"""

for r in results:
    status = "✅ SUCCÈS" if r['status'] == 'SUCCESS' else f"❌ {r['status']}"
    readme_content += f"### {r['description']}\n"
    readme_content += f"- **Status**: {status}\n"
    readme_content += f"- **Temps**: {r.get('time', 0):.1f}s\n"
    readme_content += f"- **Fichier**: `notebooks/{r['notebook']}`\n\n"

readme_content += """## Fichiers Générés

### Visualisations
- `data/01_dataset_distributions.png` - Distributions du dataset
- `data/01_keywords_frequency.png` - Fréquence des mots-clés
- `data/02_classification_results.png` - Résultats de classification
- `data/02_ner_results.png` - Résultats NER
- `data/03_graph_statistics.png` - Statistiques du graphe
- `data/03_graph_visualization.png` - Visualisation du graphe
- `data/04_rag_performance.png` - Performance du RAG

### Données JSON
- `data/01_dataset_stats.json` - Statistiques du dataset
- `data/02_nlp_results.json` - Résultats NLP
- `data/03_graph_metrics.json` - Métriques du graphe
- `data/04_rag_test_results.json` - Résultats des tests RAG

## Comment Utiliser

1. **Exécuter tous les tests**: `python run_all_tests.py`
2. **Exécuter un test spécifique**: `python notebooks/01_dataset_exploration.py`
3. **Consulter les résultats**: Voir les fichiers dans `data/`
"""

with open("data/README.md", "w", encoding='utf-8') as f:
    f.write(readme_content)

print("   ✅ README généré: data/README.md")

print("\n" + "="*70)
print("🎉 TOUS LES TESTS SONT TERMINÉS")
print("="*70)
print("\n📂 Consultez les résultats dans le dossier 'data/'")
