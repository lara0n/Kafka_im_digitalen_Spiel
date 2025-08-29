import pandas as pd
import spacy

nlp_en = spacy.load("en_core_web_sm")
nlp_de = spacy.load("de_core_news_sm")

df = pd.read_csv("steam_reviews_kafka.csv")
df = df[df["review_language"].isin(["english", "german"])]

def normalise_text(text):
    text = text.strip()
    text = " ".join(text.split())
    if text.endswith("'s"):
        text = text[:-2]
    elif text.endswith("'"):
        text = text[:-1]
    return text

def recognise_person(rev, language):
    if pd.isna(rev):
        return []

    rev = rev.strip()
    
    if language == "english":
        doc = nlp_en(rev)
        persons = {normalise_text(ent.text) for ent in doc.ents if ent.label_ == "PERSON"}
    elif language == "german":
        doc = nlp_de(rev)
        persons = {normalise_text(ent.text) for ent in doc.ents if ent.label_ == "PER"}
    else:
        return []

    persons = {p for p in persons if "kafka" not in p.lower() and "franz kafka" not in p.lower()}
    
    return list(persons)


df["persons"] = df.apply(lambda row: recognise_person(row["review"], row["review_language"]), axis=1)

person_counts_per_game = (
    df.explode("persons")
      .dropna(subset=["persons"])
      .groupby("filename")["persons"]
      .value_counts()
)

# Convert to dictionary-like structure for output
person_counts_per_game_dict = {}
for (game, person), count in person_counts_per_game.items():
    person_counts_per_game_dict.setdefault(game, {})[person] = count

# Write to file, skipping zero-counts automatically
with open("person_counts_per_game6.txt", "w", encoding="utf-8") as f:
    for game, counts in person_counts_per_game_dict.items():
        f.write(f"Game: {game}\n")
        for name, count in counts.items():  
            f.write(f"  {name}: {count}\n")
        f.write("\n")


