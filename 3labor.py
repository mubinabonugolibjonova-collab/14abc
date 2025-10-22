import re
from collections import defaultdict
from rapidfuzz import fuzz

# 📁 Dataset fayl manzili
dataset_path = r"C:\ML\kiber_dataset_clean.txt"

# 📖 Matnni o‘qish
with open(dataset_path, "r", encoding="utf-8") as f:
    text = f.read()

# ✂️ So‘zlarni ajratamiz
words = re.findall(r'[A-Za-zА-Яа-яЁёЎҚҒҲҳҚқғўҳ]+', text)
words = list(set(words))  # takrorlarni olib tashlash

# 🔠 Uzunlik bo‘yicha guruhlash
by_length = defaultdict(list)
for w in words:
    by_length[len(w)].append(w)

# 🔍 O‘xshash so‘zlarni topish
similar_pairs = []

for length, word_list in by_length.items():
    # Faqat o‘xshash uzunlikdagilarni solishtirish
    candidates = (
        by_length.get(length, []) +
        by_length.get(length - 1, []) +
        by_length.get(length + 1, [])
    )
    for w1 in word_list:
        for w2 in candidates:
            if w1 >= w2:
                continue
            if fuzz.ratio(w1, w2) > 80:  # 80% o‘xshashlik
                similar_pairs.append((w1, w2))

# 💾 Natijani saqlash
output_file = r"C:\ML\oxshash_sozlar.txt"
with open(output_file, "w", encoding="utf-8") as f:
    f.write("🟢 O‘xshash so‘zlar (80% dan yuqori):\n\n")
    for a, b in similar_pairs:
        f.write(f"{a} ⇔ {b}\n")

print(f"✅ {len(similar_pairs)} ta o‘xshash so‘z jufti topildi.")
print(f"📄 Natija: {output_file}")
