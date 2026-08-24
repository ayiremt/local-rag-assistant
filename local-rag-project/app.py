import math
import sqlite3
import json
import re

def text_to_vector(text, vocab):
    words = re.findall(r"\w+", text.lower())
    return [words.count(w) for w in vocab]

def cosine_similarity(vec_a, vec_b):
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot_product / (norm_a * norm_b)

def ask_question(query):
    try:
        with open("vocab.json", "r") as f:
            vocab = json.load(f)
    except:
        return "Lutfen once ingest.py dosyasini calistirin."

    q_vec = text_to_vector(query, vocab)

    conn = sqlite3.connect("knowledge.db")
    cursor = conn.cursor()
    cursor.execute("SELECT source, content, embedding FROM documents")
    rows = cursor.fetchall()
    conn.close()

    scored = []
    for source, content, emb_str in rows:
        doc_vec = json.loads(emb_str)
        score = cosine_similarity(q_vec, doc_vec)
        scored.append((score, source, content))

    scored.sort(key=lambda x: x[0], reverse=True)
    top_score, top_source, top_context = scored[0]

    # Guven Esigi (Threshold): 0.30 altindaki zayif eslesmeler reddedilir
    if top_score >= 0.30:
        return f"Cevap: {top_context}\nKullanilan Kaynak: {top_source} (Benzerlik Skoru: {round(top_score, 3)})"
    else:
        return f"Cevap: Bu bilgi yerel dokumanlarimda yer almiyor. (Benzerlik Skoru: {round(top_score, 3)} - Esik: 0.30)"

def main():
    print("=== Yerel RAG Asistani (Foundry Local Mimarisinde) ===")
    print("Cikmak icin: q\n")
    while True:
        q = input("Soru: ")
        if q.lower() == "q" or not q.strip():
            break
        print(ask_question(q))
        print("-" * 40)

if __name__ == "__main__":
    main()
