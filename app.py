import streamlit as st
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import os
import pickle
from src.rag_engine import RAGEngine
from src.nlp_engine import NLPEngine

# Set page config
st.set_page_config(page_title="Cyber Threat Analysis Assistant", layout="wide", page_icon="🛡️")

# Initialize Engines (Cached)
@st.cache_resource
def load_engines():
    rag = RAGEngine()
    nlp = NLPEngine()
    return rag, nlp

try:
    rag_engine, nlp_engine = load_engines()
except Exception as e:
    st.error(f"Error loading engines: {e}")
    st.stop()

def main():
    st.sidebar.title("🛡️ Cyber Assistant")
    page = st.sidebar.radio("Navigation", ["Dashboard", "Chatbot", "Graph Explorer", "Real-time Analysis"])
    
    if page == "Dashboard":
        show_dashboard()
    elif page == "Chatbot":
        show_chatbot()
    elif page == "Graph Explorer":
        show_graph()
    elif page == "Real-time Analysis":
        show_analysis()

def show_dashboard():
    st.title("📊 Threat Intelligence Dashboard")
    
    if rag_engine.df is not None:
        df = rag_engine.df
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Incidents", len(df))
        col2.metric("Knowledge Graph Nodes", rag_engine.graph.number_of_nodes() if rag_engine.graph else 0)
        col3.metric("Knowledge Graph Edges", rag_engine.graph.number_of_edges() if rag_engine.graph else 0)
        
        st.subheader("Dataset Preview")
        st.dataframe(df.head())
        
        # If we had classification labels in DF, we'd show a pie chart
        # For now, let's show length distribution of questions
        st.subheader("Question Length Distribution")
        df['length'] = df['user'].str.len()
        st.bar_chart(df['length'].head(50))
    else:
        st.warning("Data not loaded.")

def show_chatbot():
    st.title("💬 Cyber RAG Chatbot")
    st.markdown("Ask questions about cybersecurity incidents, threats, and defenses.")
    
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("What is the impact of XSS?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Analyzing Graph & Vectors..."):
                response = rag_engine.query(prompt)
                st.markdown(response)
        
        st.session_state.messages.append({"role": "assistant", "content": response})

def show_graph():
    st.title("🕸️ Knowledge Graph Explorer")
    
    if rag_engine.graph:
        # Simple stats
        st.write(f"Nodes: {rag_engine.graph.number_of_nodes()}")
        st.write(f"Edges: {rag_engine.graph.number_of_edges()}")
        
        # Visualization
        st.subheader("Graph Visualization (Subset)")
        
        # Subgraph for visualization (first 50 nodes)
        nodes = list(rag_engine.graph.nodes())[:50]
        subgraph = rag_engine.graph.subgraph(nodes)
        
        fig, ax = plt.subplots(figsize=(12, 8))
        pos = nx.spring_layout(subgraph, seed=42)
        
        # Draw nodes
        nx.draw_networkx_nodes(subgraph, pos, node_size=500, node_color='skyblue', alpha=0.8)
        # Draw edges
        nx.draw_networkx_edges(subgraph, pos, width=1.0, alpha=0.5)
        # Draw labels
        nx.draw_networkx_labels(subgraph, pos, font_size=8)
        
        st.pyplot(fig)
    else:
        st.warning("Graph not found.")

def show_analysis():
    st.title("⚡ Real-time Analysis")
    st.markdown("Enter a text snippet to classify it and extract entities.")
    
    text = st.text_area("Enter text", "The attacker used a ransomware named WannaCry to exploit the SMB vulnerability.")
    
    if st.button("Analyze"):
        with st.spinner("Processing..."):
            # Classification
            cls = nlp_engine.classify_incident(text)
            st.subheader("Classification")
            st.info(f"Label: **{cls['label']}** (Score: {cls['score']:.2f})")
            st.bar_chart(cls['all_scores'])
            
            # NER
            ents = nlp_engine.extract_entities(text)
            st.subheader("Extracted Entities")
            if ents:
                st.write(ents)
            else:
                st.write("No entities found.")

if __name__ == "__main__":
    main()
