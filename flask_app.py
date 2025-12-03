from flask import Flask, request, jsonify, render_template
from src.rag_engine import RAGEngine
from src.nlp_engine import NLPEngine
import networkx as nx
import os

app = Flask(__name__)

# Initialize Engines
print("Initializing Engines for Flask...")
try:
    rag_engine = RAGEngine()
    nlp_engine = NLPEngine()
    print("Engines Initialized.")
except Exception as e:
    print(f"Error initializing engines: {e}")
    rag_engine = None
    nlp_engine = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    if not rag_engine:
        return jsonify({"error": "RAG Engine not initialized"}), 500
        
    data = request.json
    query = data.get('query')
    
    if not query:
        return jsonify({"error": "No query provided"}), 400
        
    try:
        response = rag_engine.query(query)
        return jsonify({"query": query, "response": response})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/analyze', methods=['POST'])
def analyze():
    if not nlp_engine:
        return jsonify({"error": "NLP Engine not initialized"}), 500
        
    data = request.json
    text = data.get('text')
    
    if not text:
        return jsonify({"error": "No text provided"}), 400
        
    try:
        classification = nlp_engine.classify_incident(text)
        entities = nlp_engine.extract_entities(text)
        return jsonify({
            "text": text,
            "classification": classification,
            "entities": entities
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/graph', methods=['GET'])
def graph_stats():
    if not rag_engine or not rag_engine.graph:
        return jsonify({"error": "Graph not available"}), 500
        
    g = rag_engine.graph
    return jsonify({
        "nodes": g.number_of_nodes(),
        "edges": g.number_of_edges(),
        "node_types": list(set(nx.get_node_attributes(g, 'type').values())) if g.number_of_nodes() > 0 else []
    })

if __name__ == '__main__':
    # Run on port 5000
    app.run(host='0.0.0.0', port=5000, debug=False)
