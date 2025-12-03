import os
os.environ["USE_TF"] = "0"
os.environ["USE_TORCH"] = "1"
import pickle
import networkx as nx
import pandas as pd
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama
from src.graph_builder import GraphBuilder

class RAGEngine:
    def __init__(self, data_path="data/cybersecurity_data.csv", graph_path="data/cyber_graph.pkl"):
        print("Initializing RAG Engine (Lazy Loading)...")
        self.data_path = data_path
        self.graph_path = graph_path
        self.df = None
        self.graph = None
        self.embeddings = None
        self.vector_store = None
        self.llm_pipeline = None
        
    def _load_resources(self):
        if self.df is None:
            # Load Data
            if os.path.exists(self.data_path):
                self.df = pd.read_csv(self.data_path)
                self.df = self.df.fillna('')
            else:
                print("Warning: Data file not found.")

        if self.graph is None:
            # Load Graph
            self.gb = GraphBuilder()
            self.graph = self.gb.load_graph(self.graph_path)
        
        if self.embeddings is None:
            # Initialize Embeddings
            print("Loading Embeddings...")
            self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        
        if self.vector_store is None and self.df is not None:
            # Initialize Vector Store
            print("Building Vector Store...")
            texts = (self.df['user'].astype(str) + " " + self.df['assistant'].astype(str)).tolist()
            self.vector_store = FAISS.from_texts(texts, self.embeddings)
            
        if self.llm_pipeline is None:
            # Initialize LLM (Ollama)
            print("Loading Ollama LLM...")
            self.llm_pipeline = ChatOllama(
                model="tinyllama",
                temperature=0.7,
            )

    def retrieve_vector(self, query: str, k: int = 2) -> list:
        """
        Retrieve documents using Vector Search.
        """
        self._load_resources()
        if self.vector_store:
            docs = self.vector_store.similarity_search(query, k=k)
            return [d.page_content for d in docs]
        return []

    def retrieve_graph(self, query: str) -> list:
        """
        Retrieve context using Graph Search.
        """
        self._load_resources()
        if self.graph is None:
            return []
            
        context = []
        query_lower = query.lower()
        
        for node in self.graph.nodes():
            if str(node).lower() in query_lower:
                neighbors = list(self.graph.neighbors(node))
                context.append(f"Entity '{node}' is related to: {', '.join(neighbors[:5])}")
                if self.graph.nodes[node].get('type') == 'Incident':
                    context.append(f"Incident details: {self.graph.nodes[node].get('text')}")
        
        return list(set(context))

    def query(self, user_query: str) -> str:
        """
        Hybrid RAG Query.
        """
        self._load_resources()
        # 1. Vector Retrieval
        vector_context = self.retrieve_vector(user_query)
        
        # 2. Graph Retrieval
        graph_context = self.retrieve_graph(user_query)
        
        # 3. Combine Context
        combined_context = "\n".join(vector_context + graph_context)
        
        # 4. Generate Answer
        prompt = f"""You are a cybersecurity expert assistant. Answer the question based on the context below.

Context:
{combined_context[:2000]}

Question: {user_query}

Provide a clear, concise answer focusing on the most important information."""
        
        response = self.llm_pipeline.invoke(prompt)
        return response.content if hasattr(response, 'content') else str(response)

if __name__ == "__main__":
    rag = RAGEngine()
    q = "What is XSS?"
    print(f"Question: {q}")
    print(f"Answer: {rag.query(q)}")
