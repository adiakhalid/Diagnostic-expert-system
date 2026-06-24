"""
build_knowledge_base.py
-----------------------
Turns the raw dataset (data/training.csv) into a knowledge base
(data/knowledge_base.json) that the expert system loads at runtime.

This is the step where RAW DATA becomes KNOWLEDGE. For each disease we
look at every patient record and collect the symptoms that show up for it.
If a symptom appears for a disease, we mark it present = 1. So the rule is
a simple yes/no fact:

        IF patient has <symptom>  THEN it is a sign of <disease>  (1 = present)

Run it with:   python build_knowledge_base.py
"""

import json
import pandas as pd
# The dataset: https://www.kaggle.com/datasets/kaushil268/disease-prediction-using-machine-learning
RAW_DATA = "data/training.csv" # I take the tarin file from https://github.com/cagriefe/Disease-Prediction-Using-Machine-Learning
OUTPUT = "data/knowledge_base.json"


def build():
    df = pd.read_csv(RAW_DATA)

    # Some copies of this CSV ship with a stray empty trailing column.
    df = df.loc[:, ~df.columns.str.startswith("Unnamed")]
    df["prognosis"] = df["prognosis"].str.strip()

    symptom_columns = [c for c in df.columns if c != "prognosis"]

    # For each disease, mark every symptom that appears in its records as
    # present = 1 (a yes/no fact). A symptom that never appears for the
    # disease is simply left out.
    knowledge = {}
    for disease, records in df.groupby("prognosis"):
        # Each symptom column is just 0/1, so ".any()" is True when the
        # symptom shows up in at least one record of this disease.
        appears = records[symptom_columns].any()
        symptoms_present = appears[appears].index
        knowledge[disease] = {sym: 1 for sym in symptoms_present}

    result = {
        "symptoms": sorted(symptom_columns),
        "diseases": knowledge,
    }

    with open(OUTPUT, "w") as f:
        json.dump(result, f, indent=2)

    print(f"Built knowledge base: {len(knowledge)} diseases, "
          f"{len(symptom_columns)} symptoms -> {OUTPUT}")


if __name__ == "__main__":
    build()
