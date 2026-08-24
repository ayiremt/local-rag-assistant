import os
import sqlite3
import json
import re

def init_db():
    conn = sqlite3.connect("knowledge.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT,
            content TEXT,
            embedding TEXT
        )
    """)
    cursor.execute("DELETE FROM documents")
    conn.commit()
    conn.close()

def text_to_vector(text, vocab):
    words = re.findall(r"\w+", text.lower())
    return [words.count(w) for w in vocab]

def run_ingestion():
    init_db()
    doc_files = [f for f in os.listdir("documents") if f.endswith(".txt")]
    all_docs = []
    
    for df in doc_files:
        with open(os.path.join("documents", df), "r", encoding="utf-8") as f:
            all_docs.append((df, f.read().strip()))
            
    all_text = " ".join([d[1] for d in all_docs]).lower()
    vocab = sorted(list(set(re.findall(r"\w+", all_text))))
    
    with open("vocab.json", "w") as f:
        json.dump(vocab, f)
        
    conn = sqlite3.connect("knowledge.db")
    cursor = conn.cursor()
    for source, content in all_docs:
        vec = text_to_vector(content, vocab)
        cursor.execute("INSERT INTO documents (source, content, embedding) VALUES (?, ?, ?)", 
                       (source, content, json.dumps(vec)))
    conn.commit()
    conn.close()
    print("Ingestion tamamlandi: Dokumanlar knowledge.db veritabanina kaydedildi.")

if __name__ == "__main__":
    run_ingestion()
