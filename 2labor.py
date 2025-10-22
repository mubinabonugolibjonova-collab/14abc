import re
from docx import Document

# ======= 📁 Fayl yo‘llari =======
input_docx = r"C:\ML\kiberxavfsizlik_baza.docx"   # Asl dataset
output_txt = r"C:\ML\kiber_dataset_clean.txt"      # Tozalangan dataset
log_txt = r"C:\ML\ajratilgan_sozlar.txt"           # Ajratilgan so‘zlar logi

# ======= 1️⃣ DOCX fayldan matnni o‘qish =======
doc = Document(input_docx)
text = "\n".join([para.text for para in doc.paragraphs])

# ======= 2️⃣ Bosqichma-bosqich tozalash =======

# 1. Ortiqcha bo‘sh joylarni tozalash
clean_text = re.sub(r'\s+', ' ', text).strip()

# 2. Havolalarni (URL) o‘chirish
clean_text = re.sub(r'https?://\S+|www\.\S+', '', clean_text)

# 3. Elektron pochta manzillarini o‘chirish
clean_text = re.sub(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', '', clean_text)

# 4. Emoji belgilarni o‘chirish
emoji_pattern = re.compile(
    "[" 
    u"\U0001F600-\U0001F64F"
    u"\U0001F300-\U0001F5FF"
    u"\U0001F680-\U0001F6FF"
    u"\U0001F1E0-\U0001F1FF"
    u"\U00002500-\U00002BEF"
    u"\U00002700-\U000027BF"
    u"\U0001F900-\U0001F9FF"
    u"\U0001FA70-\U0001FAFF"
    u"\U00002600-\U000026FF"
    "]+", flags=re.UNICODE)
clean_text = emoji_pattern.sub('', clean_text)

# 5. Defis bilan bo‘lingan so‘zlarni birlashtirish
clean_text = re.sub(r'-\s*\n\s*', '', clean_text)

# 6. Yangi satrlarni tekislash
clean_text = re.sub(r'\n+', ' ', clean_text)

# 7. Ortiqcha bo‘sh joylarni qayta tekislash
clean_text = re.sub(r'\s{2,}', ' ', clean_text).strip()

# 8. Tagchiziq "_" belgilarini so‘zlardan ajratish
clean_text = re.sub(r'_', ' ', clean_text)

# 9. So‘z va raqam orasida bo‘sh joy qo‘yish
clean_text = re.sub(r'(?<=[\u0400-\u04FFA-Za-z])(?=\d)', ' ', clean_text)
clean_text = re.sub(r'(?<=\d)(?=[\u0400-\u04FFA-Za-z])', ' ', clean_text)

# 10. So‘zdan keyin bo‘sh joy va undan keyin tinish belgisi bo‘lsa — tuzatish
# Masalan: "Salom , dunyo !" → "Salom, dunyo!"
clean_text = re.sub(r'\s+([,.!?;:])', r'\1', clean_text)

# 11. Tinish belgisidan keyin bo‘sh joy bo‘lmasa — bo‘sh joy qo‘shish
# Masalan: "Salom,dunyo!" → "Salom, dunyo!"
clean_text = re.sub(r'([,.!?;:])(?=\S)', r'\1 ', clean_text)

# 12. Yakuniy normalizatsiya
clean_text = re.sub(r'\s{2,}', ' ', clean_text).strip()

# ======= 3️⃣ Qo‘shilib ketgan so‘zlarni aniqlash (katta-harf asosida) =======
pattern = r'([a-zа-яё])([A-ZА-ЯЁ])'
matches = re.findall(pattern, clean_text)
ajratilganlar = []

if matches:
    for match in matches:
        juftlik = f"{match[0]} | {match[1]}"
        ajratilganlar.append(juftlik)
else:
    ajratilganlar.append("Qo‘shilib ketgan so‘zlar topilmadi.")

# ======= 4️⃣ Natijalarni saqlash =======

# Tozalangan datasetni saqlash (.txt)
with open(output_txt, "w", encoding="utf-8") as f:
    f.write(clean_text)

# Ajratilgan so‘zlarni saqlash (.txt)
with open(log_txt, "w", encoding="utf-8") as f:
    f.write("🟢 Ajratilgan so‘zlar (katta harf asosida):\n\n")
    for item in ajratilganlar:
        f.write(item + "\n")

print("✅ Tinish belgilari va bo‘sh joylar to‘g‘rilandi.")
print(f"📄 Tozalangan fayl: {output_txt}")
print(f"📘 Ajratilgan joylar logi: {log_txt}")
