import json
import re

# Load knowledge base
with open("knowledge_base.json", "r") as f:
    KNOWLEDGE_BASE = json.load(f)

# Flatten all symptoms
ALL_SYMPTOMS = {symptom for symptoms in KNOWLEDGE_BASE.values() for symptom in symptoms}

# Synonym mapping for better recognition
SYMPTOM_SYNONYMS = {
    "stomach ache": "stomach pain",
    "throwing up": "vomiting",
    "puke": "vomiting",
    "tummy pain": "stomach pain",
    "high temperature": "fever",
    "chest tightness": "chest tightness",
    "light sensitivity": "sensitivity to light",
    "fatigue": "fatigue",
    "short of breath": "shortness of breath",
    "runny nose": "runny nose",
    "sore throat": "sore throat",
    "joint stiffness": "stiffness"
}

def clean_text(text):
    return re.sub(r"[^a-zA-Z\s]", "", text.lower())

def find_symptoms(user_input):
    """
    Extract known symptoms from user input, including synonyms
    """
    text = clean_text(user_input)
    found = set()

    # Check synonyms first
    for phrase, symptom in SYMPTOM_SYNONYMS.items():
        if phrase in text:
            found.add(symptom)
            text = text.replace(phrase, "")

    # Check original symptoms
    for symptom in ALL_SYMPTOMS:
        if symptom in text:
            found.add(symptom)

    return list(found)

def predict_disease(user_input):
    """
    Match symptoms with knowledge base and return top 3 diseases
    """
    found_symptoms = find_symptoms(user_input)
    if not found_symptoms:
        return {"error": "No recognizable symptoms found. Please try using common terms."}

    # Score diseases based on symptom overlap
    disease_scores = {}
    for disease, symptoms in KNOWLEDGE_BASE.items():
        match_count = len(set(found_symptoms) & set(symptoms))
        disease_scores[disease] = match_count / len(symptoms)

    # Sort top 3
    top_3 = sorted(disease_scores.items(), key=lambda x: x[1], reverse=True)[:3]
    top_3 = [item for item in top_3 if item[1] > 0]

    return top_3 
