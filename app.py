
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def load_data():
    return pd.read_csv("songs.csv")

def recommend(song_name):
    df = load_data()
    embeddings = model.encode(df["lyrics"].tolist())

    song_index = df[df["song"] == song_name].index[0]
    similarity = cosine_similarity([embeddings[song_index]], embeddings)[0]

    df["similarity"] = similarity
    recommendations = df.sort_values(by="similarity", ascending=False)

    return recommendations[1:4][["song", "similarity"]]
