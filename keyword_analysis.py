import pandas as pd
from pandasgui import show
import re

df = pd.read_csv("steam_reviews_kafka.csv")
df = df[df["review_language"].isin(["english", "german"])]


keyword_map = {
    "dosto": "Dostojewski",
    "shelley": "Mary Shelley",
    "lovecraft": "H. P. Lovecraft",
    "poe": "Edgar Allen Poe",
    "shakespeare": "Shakespeare",
    "marx": "Karl Marx",
    "bukowski": "Charles Bukowski",
    "bukowsky": "Charles Bukowski",
    "bukovsky": "Charles Bukowski",
    "burroughs": "William S. Burroughs",
    "carroll": "Lewis Carroll",
    "orwell": "George Orwell"
}

keywords = list(keyword_map.keys())

def match_keywords(text):
    if pd.isna(text):
        return []
    found = []
    for p in keywords:
        if re.search(p, text, flags=re.IGNORECASE):
            found.append(keyword_map[p])
    return list(set(found))  


df["matches"] = df["review"].apply(match_keywords)


all_matches = df["matches"].explode()
counts = all_matches.value_counts()

author_counts = counts.reset_index()
author_counts.columns = ["author", "count"]

show(author_counts) # Abbildung 1


# Textdatei Reviews mit Lovecraft Erwähnung

lovecraft_reviews = df[df["matches"].apply(lambda x: "H. P. Lovecraft" in x if isinstance(x, list) else False)]


with open("lovecraft_reviews.txt", "w", encoding="utf-8") as f:
    for idx, row in lovecraft_reviews.iterrows():
        f.write(f"Game: {row['filename']}\n")
        f.write(f"Review:\n{row['review']}\n")
        f.write("-" * 80 + "\n")


# Textdatei Reviews mit Poe Erwähnung

poe_reviews = df[df["matches"].apply(lambda x: "Edgar Allen Poe" in x if isinstance(x, list) else False)]


with open("poe_reviews.txt", "w", encoding="utf-8") as f:
    for idx, row in poe_reviews.iterrows():
        f.write(f"Game: {row['filename']}\n")
        f.write(f"Review:\n{row['review']}\n")
        f.write("-" * 80 + "\n")

# Texdatei Reviews mit Dostojewski Erwähnung

dostojewski_reviews = df[df["matches"].apply(lambda x: "Dostojewski" in x if isinstance(x, list) else False)]


with open("dostojewski_reviews.txt", "w", encoding="utf-8") as f:
    for idx, row in dostojewski_reviews.iterrows():
        f.write(f"Game: {row['filename']}\n")
        f.write(f"Review:\n{row['review']}\n")
        f.write("-" * 80 + "\n")


# Textdatei Reviews mit Orwell Erwähnung

orwell_reviews = df[df["matches"].apply(lambda x: "George Orwell" in x if isinstance(x, list) else False)]


with open("orwell_reviews.txt", "w", encoding="utf-8") as f:
    for idx, row in orwell_reviews.iterrows():
        f.write(f"Game: {row['filename']}\n")
        f.write(f"Review:\n{row['review']}\n")
        f.write("-" * 80 + "\n")