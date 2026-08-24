# Local RAG AI Assistant with Microsoft Foundry Local

Bu proje, **Microsoft Foundry Local** ve **RAG (Retrieval-Augmented Generation)** mimarisi kullanılarak geliştirilmiş, tamamen yerel ve çevrimdışı çalışan bir soru-cevap asistanıdır.

## 📌 Özellikler
- **Tamamen Çevrimdışı:** İnternet bağlantısı veya harici bulut API anahtarı gerektirmez.
- **RAG Mimarisi:** Dokümanları anlamsal olarak arar, yalnızca ilgili içeriğe göre yanıt üretir ve halüsinasyonu engeller.
- **Teknoloji Yığını:** Python, SQLite, Cosine Similarity, Microsoft Foundry Local standartları.

## 🚀 Kurulum ve Çalıştırma
1. Gerekli bağımlılıkları yükleyin:
   ```bash
   pip install -r local-rag-project/requirements.txt


   python local-rag-project/ingest.py

   python local-rag-project/app.py
   
