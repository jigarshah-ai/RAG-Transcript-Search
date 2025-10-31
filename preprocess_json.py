"""Preprocess JSON transcripts to build an embeddings dataframe.

This script reads all JSON transcripts in the `jsons/` directory, generates
vector embeddings for each chunk via a local Ollama embedding model, attaches
chunk IDs and embeddings, aggregates records into a pandas DataFrame, and
persists the result to `embeddings.joblib` for fast retrieval during queries.
"""

import requests
import os
import json
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import joblib

def create_embedding(text_list):
    """Return embeddings for a list of strings using Ollama's embed API.

    Parameters
    ----------
    text_list : list[str]
        List of texts to embed in a single request.

    Returns
    -------
    list[list[float]]
        Embeddings with one vector per input text.
    """
    # API reference: https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()["embeddings"]
    return embedding


jsons = os.listdir("jsons")  # Discover all transcript JSON files
my_dicts = []  # Accumulator for normalized chunk records
chunk_id = 0   # Monotonic ID assigned to each chunk across all files

for json_file in jsons:
    # Read transcript JSON and embed all chunk texts in a single batch call
    with open(f"jsons/{json_file}") as f:
        content = json.load(f)
    print(f"Creating Embeddings for {json_file}")
    embeddings = create_embedding([c['text'] for c in content['chunks']])

    # Attach metadata: global chunk_id and corresponding embedding vector
    for i, chunk in enumerate(content['chunks']):
        chunk['chunk_id'] = chunk_id
        chunk['embedding'] = embeddings[i]
        chunk_id += 1
        my_dicts.append(chunk)

df = pd.DataFrame.from_records(my_dicts)
# Persist the dataframe with embeddings for downstream retrieval
joblib.dump(df, 'embeddings.joblib')

