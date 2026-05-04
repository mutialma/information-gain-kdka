import math

def entropy(pos, neg):
    total = pos + neg
    if total == 0:
        return 0
    p_pos = pos / total if pos != 0 else 0
    p_neg = neg / total if neg != 0 else 0

    ent = 0
    if p_pos > 0:
        ent -= p_pos * math.log2(p_pos)
    if p_neg > 0:
        ent -= p_neg * math.log2(p_neg)
    return ent

v = int(input("Masukkan jumlah subset (v): "))

subset = []
total_pos = 0
total_neg = 0

for i in range(v):
    print(f"\nSubset ke-{i+1}")
    pos = int(input("Jumlah positif: "))
    neg = int(input("Jumlah negatif: "))
    subset.append((pos, neg))
    total_pos += pos
    total_neg += neg


entropy_root = entropy(total_pos, total_neg)

weighted_entropy = 0
total = total_pos + total_neg

for pos, neg in subset:
    subset_total = pos + neg
    weighted_entropy += (subset_total / total) * entropy(pos, neg)

gain = entropy_root - weighted_entropy

print("\nEntropy Root:", round(entropy_root, 4))
print("Information Gain:", round(gain, 4))