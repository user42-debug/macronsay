import pickle
from generate_speech import generate_speech
from generate_dict import generate_dict
import os
import pandas as pd
import argparse

def main():
    if not os.path.isfile("model.pkl"):
        df = pd.read_csv('https://raw.githubusercontent.com/rubingshen/ioia/refs/heads/main/Macron%20speeches.csv')
        trigrams = generate_dict(df)
        with open("model.pkl", "wb") as f:
            pickle.dump(trigrams, f)


    else:
        with open("model.pkl", "rb") as f:
            trigrams = pickle.load(f)


    parser = argparse.ArgumentParser(description="Macron speech generator")

    parser.add_argument("text", type=str, help="Texte de départ")
    parser.add_argument("--max-words", type=int, default=50, help="Nombre max de mots")

    args = parser.parse_args()

    generate_speech(trigrams, args.text, args.max_words)

if __name__ == "__main__":
    main()