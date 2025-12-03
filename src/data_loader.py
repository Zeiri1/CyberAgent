from datasets import load_dataset
import pandas as pd
import os

def load_data():
    print("Loading dataset...")
    try:
        dataset = load_dataset("AlicanKiraz0/Cybersecurity-Dataset-v1")
        print("Dataset loaded.")
        
        # Convert to pandas dataframe for easier handling
        # Check splits
        if 'train' in dataset:
            df = pd.DataFrame(dataset['train'])
        else:
            # Fallback if no train split
            df = pd.DataFrame(dataset[list(dataset.keys())[0]])
            
        print(f"Shape: {df.shape}")
        print("Columns:", df.columns)
        print("First 5 rows:")
        print(df.head())
        
        # Save to csv for inspection
        os.makedirs("data", exist_ok=True)
        df.to_csv("data/cybersecurity_data.csv", index=False)
        print("Saved to data/cybersecurity_data.csv")
        return df
    except Exception as e:
        print(f"Error loading dataset: {e}")
        return None

if __name__ == "__main__":
    load_data()
