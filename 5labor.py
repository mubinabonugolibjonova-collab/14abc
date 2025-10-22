import os

# === 1. Dataset manzili ===
dataset_path = r"C:\ML\kiber_dataset.txt"

# Agar fayl mavjudligini tekshiramiz
if not os.path.exists(dataset_path):
    # Namuna uchun avtomatik dataset yaratamiz
    sample_text = """Kiberxavfsizlik — bu axborot tizimlarini himoya qilish jarayoni.
Huquqiy asoslar va qonunlar foydalanuvchilarning huquqlarini kafolatlaydi.
Kiberjinoyatlar turli shakllarda sodir etiladi va ularga qarshi chora ko‘riladi.
Axborot texnologiyalari va raqamli xavfsizlik sohasida mutaxassislar muhim rol o‘ynaydi."""
    with open(dataset_path, "w", encoding="utf-8") as f:
        f.write(sample_text)
    print("⚠️ 'kiber_dataset.txt' fayli topilmadi. Namunaviy dataset yaratildi.\n")

# === 2. Faylni o‘qish ===
with open(dataset_path, "r", encoding="utf-8") as f:
    data = f.read()

# Matnni 3 qismga bo‘lamiz
parts = data.split()
n = len(parts)
part_size = n // 3

texts = [
    " ".join(parts[:part_size]),
    " ".join(parts[part_size:2 * part_size]),
    " ".join(parts[2 * part_size:])
]

# Fayllarga yozish
for i in range(3):
    with open(f"C:\\ML\\fayl{i+1}.txt", "w", encoding="utf-8") as f:
        f.write(texts[i])

print("✅ Dataset 3 ta faylga bo‘lindi: fayl1.txt, fayl2.txt, fayl3.txt\n")

# === 3. KMP algoritmi ===
def kmp_search(pattern, text):
    m = len(pattern)
    n = len(text)
    if m == 0 or n == 0:
        return 0
    lps = [0] * m
    j = 0
    compute_lps(pattern, m, lps)
    i = 0
    count = 0
    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == m:
            count += 1
            j = lps[j - 1]
        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return count

def compute_lps(pattern, m, lps):
    length = 0
    i = 1
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

# === 4. Fayllarni taqqoslash funksiyasi ===
def file_similarity(file1, file2):
    with open(file1, "r", encoding="utf-8") as f1, open(file2, "r", encoding="utf-8") as f2:
        text1 = f1.read()
        text2 = f2.read()

    if len(text1.strip()) == 0 or len(text2.strip()) == 0:
        return 0.0

    # Har bir fayldan qisqa parcha olib solishtiramiz
    match_count = 0
    sub_len = 50
    for i in range(0, len(text1) - sub_len, sub_len):
        sub_text = text1[i:i + sub_len]
        match_count += kmp_search(sub_text, text2)

    similarity = (match_count * sub_len) / max(len(text1), 1) * 100
    return round(similarity, 2)

# === 5. O‘xshashlikni hisoblash ===
print("⏳ O‘xshashlik darajasi hisoblanmoqda...\n")

f1, f2, f3 = r"C:\ML\fayl1.txt", r"C:\ML\fayl2.txt", r"C:\ML\fayl3.txt"
sim12 = file_similarity(f1, f2)
sim13 = file_similarity(f1, f3)
sim23 = file_similarity(f2, f3)

# === 6. Natija ===
print(f"🟢 fayl1 ↔ fayl2 o‘xshashligi: {sim12}%")
print(f"🟢 fayl1 ↔ fayl3 o‘xshashligi: {sim13}%")
print(f"🟢 fayl2 ↔ fayl3 o‘xshashligi: {sim23}%")
print("\n✅ Hisoblash tugadi.")
