from temple import currentmodel
from ghat import ghatmodel
from food import foodmodel

import math
from collections import Counter

import pandas as pd


def cosine_similarity(s1, s2):
    word1 = s1.lower().split()
    word2 = s2.lower().split()

    # Count word in word1&word2 sen
    f1 = Counter(word1)
    f2 = Counter(word2)

    # Total Count word of f1&f2
    dot_product = sum(f1[word] * f2[word] for word in f1)

    # Sum of f1&f2 count, do square,add then sqrt
    magnitude1 = math.sqrt(sum(x * x for x in f1.values()))
    magnitude2 = math.sqrt(sum(x * x for x in f2.values()))

    if magnitude1 == 0 or magnitude2 == 0:
        return 0
    return dot_product / (magnitude1 * magnitude2)


enter = input("Enter ghat/temple: ").lower().strip()

# compare each word with temple_synonyms whose pos in 0, 1 is our temples name
temple_score = max(cosine_similarity(enter, word) for word in currentmodel[0])

ghat_score = max(cosine_similarity(enter, word) for word in ghatmodel[0])

food_score = max(cosine_similarity(enter, word) for word in foodmodel[0])

highest_score = max(temple_score, ghat_score, food_score)

scores = {
    temple_score: currentmodel[1],
    ghat_score: ghatmodel[1],
    food_score: foodmodel[1],
}

pos_score = max(scores)

if highest_score >= 0.3:
    print(scores[highest_score])
else:
    print("Not found")
