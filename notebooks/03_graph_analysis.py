"""
🕸️ Notebook 3: Analyse du Knowledge Graph
==========================================
Analyse et visualisation du graphe incidents-entités
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pickle
import networkx as nx
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import pandas as pd

# Configuration
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 8)

print("="*70)
print("🕸️ ANALYSE DU KNOWLEDGE GRAPH")
print("="*70)

# 1. CHARGEMENT DU GRAPHE
print("\n1️⃣ Chargement du graphe...")
try:
    with open("data/cyber_graph.pkl", "rb") as f:
        graph = pickle.load(f)
    print(f"   ✅ Graphe chargé: {graph.number_of_nodes()} nœuds, {graph.number_of_edges()} arêtes")
except FileNotFoundError:
    print("   ⚠️  Graphe non trouvé. Exécutez d'abord: python -m src.graph_builder")
    exit(1)

# 2. STATISTIQUES GÉNÉRALES
print("\n2️⃣ Statistiques générales du graphe:")
print(f"   Nombre de nœuds: {graph.number_of_nodes()}")
print(f"   Nombre d'arêtes: {graph.number_of_edges()}")
print(f"   Densité: {nx.density(graph):.6f}")
print(f"   Graphe connexe: {'Oui' if nx.is_connected(graph) else 'Non'}")

if not nx.is_connected(graph):
    components = list(nx.connected_components(graph))
    print(f"   Nombre de composantes connexes: {len(components)}")
    print(f"   Taille de la plus grande composante: {len(max(components, key=len))}")

# 3. ANALYSE DES TYPES DE NŒUDS
print("\n3️⃣ Analyse des types de nœuds:")
node_types = {}
for node in graph.nodes():
    node_type = graph.nodes[node].get('type', 'Unknown')
    node_types[node_type] = node_types.get(node_type, 0) + 1

print("\n   Distribution des types:")
for node_type, count in sorted(node_types.items(), key=lambda x: x[1], reverse=True):
    print(f"   - {node_type}: {count} ({count/graph.number_of_nodes()*100:.1f}%)")

# 4. ANALYSE DES CATÉGORIES D'INCIDENTS
print("\n4️⃣ Analyse des catégories d'incidents:")
categories = []
for node in graph.nodes():
    if graph.nodes[node].get('type') == 'Incident':
        category = graph.nodes[node].get('category')
        if category:
            categories.append(category)

category_counts = Counter(categories)
print("\n   Distribution des catégories:")
for category, count in category_counts.most_common():
    print(f"   - {category}: {count} ({count/len(categories)*100:.1f}%)")

# 5. ANALYSE DE CENTRALITÉ
print("\n5️⃣ Analyse de centralité:")

# Degré de centralité
degree_centrality = nx.degree_centrality(graph)
top_degree = sorted(degree_centrality.items(), key=lambda x: x[1], reverse=True)[:10]

print("\n   Top 10 nœuds par degré de centralité:")
for node, centrality in top_degree:
    node_type = graph.nodes[node].get('type', 'Unknown')
    print(f"   - {node} ({node_type}): {centrality:.4f}")

# Betweenness centrality (sur sous-graphe pour performance)
if graph.number_of_nodes() > 100:
    print("\n   ⏱️  Calcul de betweenness centrality sur sous-graphe...")
    subgraph = graph.subgraph(list(graph.nodes())[:100])
    betweenness = nx.betweenness_centrality(subgraph)
else:
    betweenness = nx.betweenness_centrality(graph)

top_betweenness = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:5]
print("\n   Top 5 nœuds par betweenness centrality:")
for node, centrality in top_betweenness:
    print(f"   - {node}: {centrality:.4f}")

# 6. ANALYSE DES DEGRÉS
print("\n6️⃣ Analyse des degrés:")
degrees = [graph.degree(node) for node in graph.nodes()]
print(f"   Degré moyen: {sum(degrees)/len(degrees):.2f}")
print(f"   Degré médian: {sorted(degrees)[len(degrees)//2]}")
print(f"   Degré maximum: {max(degrees)}")
print(f"   Degré minimum: {min(degrees)}")

# 7. VISUALISATIONS
print("\n7️⃣ Génération des visualisations...")

# Figure 1: Distribution des types de nœuds
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

types, counts = zip(*sorted(node_types.items(), key=lambda x: x[1], reverse=True))
axes[0, 0].bar(types, counts, color='steelblue', edgecolor='black')
axes[0, 0].set_ylabel("Nombre de nœuds")
axes[0, 0].set_title("Distribution des Types de Nœuds", fontweight='bold')
axes[0, 0].grid(axis='y', alpha=0.3)

# Distribution des catégories
if category_counts:
    cats, cat_counts = zip(*category_counts.most_common())
    axes[0, 1].barh(cats, cat_counts, color='lightcoral', edgecolor='black')
    axes[0, 1].set_xlabel("Nombre d'incidents")
    axes[0, 1].set_title("Distribution des Catégories d'Incidents", fontweight='bold')
    axes[0, 1].invert_yaxis()

# Distribution des degrés
axes[1, 0].hist(degrees, bins=30, color='lightgreen', edgecolor='black', alpha=0.7)
axes[1, 0].set_xlabel("Degré")
axes[1, 0].set_ylabel("Fréquence")
axes[1, 0].set_title("Distribution des Degrés des Nœuds", fontweight='bold')
axes[1, 0].axvline(sum(degrees)/len(degrees), color='red', linestyle='--',
                   label=f'Moyenne: {sum(degrees)/len(degrees):.1f}')
axes[1, 0].legend()

# Top nœuds par centralité
top_nodes, top_centralities = zip(*top_degree[:10])
top_labels = [f"{node[:20]}..." if len(str(node)) > 20 else str(node) for node in top_nodes]
axes[1, 1].barh(range(len(top_labels)), top_centralities, color='lightyellow', edgecolor='black')
axes[1, 1].set_yticks(range(len(top_labels)))
axes[1, 1].set_yticklabels(top_labels, fontsize=8)
axes[1, 1].set_xlabel("Degré de centralité")
axes[1, 1].set_title("Top 10 Nœuds par Centralité", fontweight='bold')
axes[1, 1].invert_yaxis()

plt.tight_layout()
plt.savefig("data/03_graph_statistics.png", dpi=150, bbox_inches='tight')
print("   ✅ Sauvegardé: data/03_graph_statistics.png")

# Figure 2: Visualisation du graphe (sous-graphe)
print("\n   Génération de la visualisation du graphe...")
fig, ax = plt.subplots(figsize=(16, 12))

# Sélectionner un sous-graphe pour la visualisation
if graph.number_of_nodes() > 50:
    # Prendre les nœuds les plus connectés
    top_nodes_list = [node for node, _ in top_degree[:50]]
    subgraph = graph.subgraph(top_nodes_list)
else:
    subgraph = graph

# Layout
pos = nx.spring_layout(subgraph, k=1, iterations=50, seed=42)

# Couleurs par type
node_colors = []
for node in subgraph.nodes():
    node_type = subgraph.nodes[node].get('type', 'Unknown')
    if node_type == 'Incident':
        node_colors.append('lightcoral')
    elif node_type == 'Entity':
        node_colors.append('lightblue')
    else:
        node_colors.append('lightgray')

# Tailles par degré
node_sizes = [subgraph.degree(node) * 100 for node in subgraph.nodes()]

# Dessiner
nx.draw_networkx_nodes(subgraph, pos, node_color=node_colors, node_size=node_sizes, 
                       alpha=0.7, edgecolors='black', linewidths=1)
nx.draw_networkx_edges(subgraph, pos, alpha=0.2, width=1)

# Labels pour les nœuds importants
labels = {}
for node in subgraph.nodes():
    if subgraph.degree(node) > 2:  # Seulement les nœuds bien connectés
        label = str(node)
        labels[node] = label[:15] + "..." if len(label) > 15 else label

nx.draw_networkx_labels(subgraph, pos, labels, font_size=8, font_weight='bold')

ax.set_title(f"Visualisation du Knowledge Graph (Top {len(subgraph.nodes())} nœuds)", 
             fontsize=14, fontweight='bold')
ax.axis('off')

# Légende
from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor='lightcoral', edgecolor='black', label='Incidents'),
    Patch(facecolor='lightblue', edgecolor='black', label='Entités')
]
ax.legend(handles=legend_elements, loc='upper right', fontsize=10)

plt.tight_layout()
plt.savefig("data/03_graph_visualization.png", dpi=150, bbox_inches='tight')
print("   ✅ Sauvegardé: data/03_graph_visualization.png")

# 8. SAUVEGARDE DES MÉTRIQUES
print("\n8️⃣ Sauvegarde des métriques...")
metrics = {
    'nodes': graph.number_of_nodes(),
    'edges': graph.number_of_edges(),
    'density': nx.density(graph),
    'avg_degree': sum(degrees)/len(degrees),
    'node_types': node_types,
    'categories': dict(category_counts),
    'top_central_nodes': [{'node': str(node), 'centrality': cent} for node, cent in top_degree[:10]]
}

import json
with open("data/03_graph_metrics.json", "w") as f:
    json.dump(metrics, f, indent=2)
print("   ✅ Sauvegardé: data/03_graph_metrics.json")

print("\n" + "="*70)
print("✅ ANALYSE DU KNOWLEDGE GRAPH TERMINÉE")
print("="*70)
print("\n📁 Fichiers générés:")
print("   - data/03_graph_statistics.png")
print("   - data/03_graph_visualization.png")
print("   - data/03_graph_metrics.json")
