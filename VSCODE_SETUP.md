# 🚀 Guide d'Exécution avec VS Code

Ce guide détaille les étapes pour configurer et exécuter le projet **Cyber Graph RAG** dans Visual Studio Code.

## 📋 Prérequis

1.  **Visual Studio Code** installé.
2.  **Python 3.8+** installé.
3.  **Ollama** installé et le modèle `llama3.2:3b` téléchargé.
    *   Télécharger Ollama : [ollama.com](https://ollama.com)
    *   Commande : `ollama pull llama3.2:3b`

## 🛠️ 1. Ouverture du Projet

1.  Lancez **VS Code**.
2.  Allez dans **File > Open Folder...**
3.  Sélectionnez le dossier `cyber_graph_rag`.

## 🐍 2. Configuration de l'Environnement Python

Il est recommandé d'utiliser un environnement virtuel.

1.  Ouvrez un terminal dans VS Code (**Terminal > New Terminal** ou `Ctrl+ù`).
2.  Créez l'environnement virtuel :
    ```bash
    python -m venv venv
    ```
3.  Activez l'environnement :
    *   **Windows** :
        ```powershell
        .\venv\Scripts\Activate
        ```
    *   **Mac/Linux** :
        ```bash
        source venv/bin/activate
        ```
4.  VS Code peut vous demander de sélectionner cet environnement pour le projet. Acceptez ou sélectionnez-le manuellement en cliquant sur la version de Python en bas à droite.

## 📦 3. Installation des Dépendances

Dans le terminal activé, exécutez :

```bash
pip install -r requirements.txt
```

## 🧠 4. Exécution du Pipeline d'Analyse

    ```

> **Note** : Assurez-vous qu'Ollama tourne en arrière-plan pour les étapes 4 et suivantes.

## 🌐 5. Lancement de l'Application Web

Pour lancer l'interface Chatbot :

1.  Assurez-vous qu'Ollama est lancé.
2.  Exécutez le script de l'application :
    ```bash
    python flask_app.py
    ```
3.  Ouvrez votre navigateur à l'adresse indiquée (généralement `http://127.0.0.1:5000`).

## 🐞 Débogage dans VS Code

Pour déboguer un script :
1.  Ouvrez le fichier (ex: `flask_app.py`).
2.  Allez dans l'onglet **Run and Debug** (à gauche).
3.  Cliquez sur **Run and Debug** et sélectionnez "Python File".
