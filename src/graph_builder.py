import networkx as nx
import pandas as pd
from src.nlp_engine import NLPEngine
from src.data_loader import load_data
import pickle
import os

class GraphBuilder:
    def __init__(self):
        self.graph = nx.Graph()
        self.nlp = NLPEngine()
        
    def build_graph(self, df: pd.DataFrame, limit: int = 100):
        """
        Builds the graph from the dataframe.
        Limit: number of rows to process (for demo purposes).
        """
        print(f"Building graph with {limit} items...")
        
        # Process subset
        subset = df.head(limit)
        
        for index, row in subset.iterrows():
            # Use Question as the Incident Node (or a hash)
            incident_id = f"incident_{index}"
            incident_text = row.get('user', '') # Assuming 'user' column has the question/prompt
            if not incident_text:
                continue
                
            # Add Incident Node
            # We can classify it here too
            classification = self.nlp.classify_incident(incident_text)
            incident_type = classification['label']
            
            self.graph.add_node(
                incident_id, 
                type="Incident", 
                text=incident_text, 
                category=incident_type,
                response=row.get('assistant', '')
            )
            
            # Extract Entities
            entities = self.nlp.extract_entities(incident_text)
            
            for ent in entities:
                entity_text = ent['word']
                entity_type = ent['entity_group']
                
                # Add Entity Node
                self.graph.add_node(
                    entity_text, 
                    type="Entity", 
                    entity_type=entity_type
                )
                
                # Add Edge
                self.graph.add_edge(incident_id, entity_text, relation="MENTIONS")
                
        print(f"Graph built: {self.graph.number_of_nodes()} nodes, {self.graph.number_of_edges()} edges.")
        return self.graph

    def save_graph(self, path="data/cyber_graph.pkl"):
        with open(path, 'wb') as f:
            pickle.dump(self.graph, f)
        print(f"Graph saved to {path}")

    def load_graph(self, path="data/cyber_graph.pkl"):
        if os.path.exists(path):
            with open(path, 'rb') as f:
                self.graph = pickle.load(f)
            return self.graph
        return None

if __name__ == "__main__":
    # Test
    df = load_data()
    if df is not None:
        builder = GraphBuilder()
        # Limit to 20 for quick test
        builder.build_graph(df, limit=100)
        builder.save_graph()
