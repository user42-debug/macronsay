
import pickle
import re


def generate_dict(df):
    res = {}
    count = 1
    for speech in df["content"]:
        print(f"Speech n{count}")
        count += 1
        lower_text = speech.lower()
        lower_text = re.sub(r"[^\w\s]", "", lower_text)
        lower_text = ["<BOS>"] + lower_text.split()
        for elt in range(len(lower_text)-1):
            if not (lower_text[elt], lower_text[elt+1]) in res:
                res[(lower_text[elt], lower_text[elt+1])] = {}
            if elt < len(lower_text) - 2:
                if lower_text[elt+2] in res[(lower_text[elt], lower_text[elt+1])]:
                    res[(lower_text[elt], lower_text[elt+1])][lower_text[elt+2]] += 1
                else:
                    res[(lower_text[elt], lower_text[elt+1])][lower_text[elt+2]] = 1
            else:
                if "<EOS>" in res[(lower_text[elt], lower_text[elt+1])]:
                    res[(lower_text[elt], lower_text[elt+1])]["<EOS>"] += 1
                else:
                    res[(lower_text[elt], lower_text[elt+1])]["<EOS>"] = 1
    return res

