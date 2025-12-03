import pandas as pd
import os
os.environ["USE_TF"] = "0"
os.environ["USE_TORCH"] = "1"
from src.rag_engine import RAGEngine

print("Testing RAG Engine Init...")
try:
    rag = RAGEngine()
    print("Success!")
except Exception as e:
    print(f"Failed: {e}")
    import traceback
    traceback.print_exc()

print("\nChecking Data for NaNs...")
df = pd.read_csv("data/cybersecurity_data.csv")
print("User NaNs:", df['user'].isna().sum())
print("Assistant NaNs:", df['assistant'].isna().sum())

# Check for non-string types
print("User non-strings:", df[~df['user'].apply(lambda x: isinstance(x, str))])
print("Assistant non-strings:", df[~df['assistant'].apply(lambda x: isinstance(x, str))])
