import requests
from bs4 import BeautifulSoup
from docx import Document

# Saytlar ro‘yxati
urls = [
    "https://lex.uz/docs/20596",  # Masalan: O‘zbekiston Respublikasining Jinoyat kodeksi
    "https://lex.uz/docs/111453", # Ma'muriy javobgarlik to‘g‘risidagi kodeks
    "https://lex.uz/docs/5398568" # Axborot xavfsizligi haqida qaror
]

doc = Document()
doc.add_heading("Kiberxavfsizlik va qonunchilik bazasi", level=1)

for url in urls:
    print(f"🔍 Yig‘ilmoqda: {url}")
    response = requests.get(url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "lxml")
        text = soup.get_text()
        doc.add_paragraph(f"\n=== {url} ===\n")
        doc.add_paragraph(text)
    else:
        print(f"⚠️ Xatolik: {response.status_code} ({url})")

doc.save("kiberxavfsizlik_baza.docx")
print("✅ Ma'lumotlar bazasi 'kiberxavfsizlik_baza.docx' fayliga saqlandi.")
