import os
os.environ["USE_TF"] = "0"
os.environ["USE_TORCH"] = "1"
import torch
from transformers import pipeline
from typing import List, Dict, Any

class NLPEngine:
    def __init__(self):
        print("Initializing NLP Engine (Lazy Loading)...")
        self.device = 0 if os.environ.get("USE_TF") != "0" else -1
        self.ner_pipeline = None
        self.classifier = None
        
        self.candidate_labels = [
            "Phishing", 
            "Malware", 
            "Vulnerability", 
            "DDoS", 
            "Ransomware", 
            "Social Engineering",
            "Data Breach",
            "Insider Threat"
        ]

    def _load_ner(self):
        if self.ner_pipeline is None:
            print("Loading NER model...")
            self.ner_pipeline = pipeline(
                "ner", 
                model="dslim/bert-base-NER", 
                aggregation_strategy="simple",
                device=self.device,
                framework="pt"
            )

    def _load_classifier(self):
        if self.classifier is None:
            print("Loading Zero-Shot Classification model...")
            self.classifier = pipeline(
                "zero-shot-classification",
                model="facebook/bart-large-mnli",
                device=self.device,
                framework="pt"
            )

    def extract_entities(self, text: str) -> List[Dict[str, Any]]:
        """
        Extracts entities like IP, Software, Organization, etc.
        """
        self._load_ner()
        entities = self.ner_pipeline(text)
        # Post-process if needed
        return entities

    def classify_incident(self, text: str) -> Dict[str, Any]:
        """
        Classifies the incident into categories.
        """
        self._load_classifier()
        result = self.classifier(text, self.candidate_labels)
        return {
            "label": result['labels'][0],
            "score": result['scores'][0],
            "all_scores": dict(zip(result['labels'], result['scores']))
        }

if __name__ == "__main__":
    # Test
    engine = NLPEngine()
    text = "The attacker used a ransomware named WannaCry to exploit the SMB vulnerability in Windows systems."
    
    print("\n--- Entities ---")
    print(engine.extract_entities(text))
    
    print("\n--- Classification ---")
    print(engine.classify_incident(text))
