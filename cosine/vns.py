import math
from collections import Counter

def cosine_similarity(s1, s2):
    words1 = s1.lower().split()
    words2 = s2.lower().split()

    f1 = Counter(words1)
    f2 = Counter(words2)

    dot_product = sum(f1[word] * f2[word] for word in f1)
    magnitude1 = math.sqrt(sum(x * x for x in f1.values()))
    magnitude2 = math.sqrt(sum(x * x for x in f2.values()))

    if magnitude1 == 0 or magnitude2 == 0:
        return 0
    return dot_product / (magnitude1 * magnitude2)

options = [
    "Varanasi to Delhi by Train",
    "Varanasi to Delhi by Bus",
    "Varanasi to Delhi by Air",
]

query = input("How would you like to travel? ")

best_score = -1
best_option = None

for option in options:
    score = cosine_similarity(query, option)

    print(option, score)

    if score > best_score:
        best_score = score
        best_option = option

print("Best match:", best_option)
print("Similarity:", best_score)
