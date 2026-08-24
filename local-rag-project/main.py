import math
import sqlite3
import json
import re

def init_db():
    conn = sqlite3.connect("rag_data.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS knowledge_base (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT,
            embedding TEXT
        )
    """)
    conn.commit()
    conn.close()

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

def main():
    print("🚀 Sistem baslatiliyor...")
    init_db()

    documents = [
        "Microsoft Foundry Local, yapay zeka modellerini bulut olmadan yerel cihazda calistirir ve SDK saglar.",
        "RAG mimarisi, harici belgelerden bilgi getirerek halusinasyonu engeller ve kaynakli cevap verir.",
        "SQLite, tek bir dosya icinde calisan, sunucusuz, hizli ve hafif bir yerel iliskisel veritabanidir.",
        "Bu proje, yaz okulu ve staj kapsaminda gelistirilmis tamamen cevrimdisi bir soru-cevap asistanidir."
    ]

    all_text = " ".join(documents).lower()
    vocab = sorted(list(set(re.findall(r"\w+", all_text))))

    conn = sqlite3.connect("rag_data.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM knowledge_base")
    print("📄 Dokumanlar ve vektorler SQLite veritabanina kaydediliyor...")
    
    for doc in documents:
        vec = text_to_vector(doc, vocab)
        cursor.execute("INSERT INTO knowledge_base (content, embedding) VALUES (?, ?)", (doc, json.dumps(vec)))
    conn.commit()
    conn.close()

    print("\n✅ Asistan hazir! Sorunuzu yazabilirsiniz (Cikmak icin: q)\n")

    while True:
        query = input("Soru Sorun: ")
        if query.lower() == "q" or not query.strip():
            break

        q_vec = text_to_vector(query, vocab)

        conn = sqlite3.connect("rag_data.db")
        cursor = conn.cursor()
        cursor.execute("SELECT content, embedding FROM knowledge_base")
        rows = cursor.fetchall()
        conn.close()

        scored_docs = []
        for content, emb_str in rows:
            doc_vec = json.loads(emb_str)
            score = cosine_similarity(q_vec, doc_vec)
            scored_docs.append((score, content))

        scored_docs.sort(key=lambda x: x[0], reverse=True)
        top_score, top_context = scored_docs[0]

        print("\n--- ASISTANIN CEVABI ---")
        if top_score > 0.0:
            print("Baglamdan Alinan Yanit: " + str(top_context))
            print("(Kaynak Dokuman / Benzerlik Skoru: %" + str(round(top_score * 100, 1)) + ")")
            print("-" * 30 + "\n")
        else:
            print("Bu bilgi yerel dokumanlarimda yer almiyor.")
            print("(Kaynak: Eslisen dokuman bulunamadi)")
            print("-" * 30 + "\n")

if __name__ == "__main__":
    main()
