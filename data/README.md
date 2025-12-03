# Résultats des Tests - Cyber Graph RAG

**Date**: 2025-11-24 22:51:41

## Résumé

- **Tests réussis**: 0/4
- **Temps total**: 30.1s (0.5min)

## Détails des Tests

### Exploration du Dataset
- **Status**: ❌ FAILED
- **Temps**: 3.9s
- **Fichier**: `notebooks/01_dataset_exploration.py`

### Test NER & Classification
- **Status**: ❌ FAILED
- **Temps**: 0.1s
- **Fichier**: `notebooks/02_nlp_testing.py`

### Analyse du Knowledge Graph
- **Status**: ❌ FAILED
- **Temps**: 3.2s
- **Fichier**: `notebooks/03_graph_analysis.py`

### Test du Système RAG
- **Status**: ❌ FAILED
- **Temps**: 22.9s
- **Fichier**: `notebooks/04_rag_testing.py`

## Fichiers Générés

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
