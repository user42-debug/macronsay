import re
import random

def weighted_choice(candidates):
    words = list(candidates.keys())
    weights = list(candidates.values())
    return random.choices(words, weights=weights, k=1)[0]

def generate_speech(dict, beg, max_words=50):
    lower_text = beg.lower()
    lower_text = re.sub(r"[^\w\s]", "", lower_text)
    speech = ["<BOS>"] + lower_text.split()
    print(lower_text, end=" ")
    while len(speech) < max_words:
        cur = speech[-2], speech[-1]
        if not dict[cur]:
            break
        next = weighted_choice(dict[cur])
        
        if next == "<EOS>":
            break
        print(next, end=" ")
        speech.append(next)
    
    res = ""
    for i in speech:
        if i != "<BOS>":
            res += i + " "
    return res
