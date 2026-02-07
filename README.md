# 🏨 cRAG Hotel Automatic Invoice Generator

An intelligent hotel billing system built using **Corrective RAG (cRAG)** principles.

This project demonstrates how AI can:
- retrieve booking information  
- validate data quality  
- prevent wrong billing  
- calculate tariffs automatically  
- generate structured invoices  

Built as a prototype toward production-grade financial automation.

---

## 🚀 Features

✅ Room tariff auto calculation  
✅ Stay duration computation  
✅ GST calculation  
✅ Advance deduction  
✅ Balance payable  
✅ cRAG validation layer  
✅ Streamlit user interface  
✅ Modular architecture  
✅ FAISS-based retrieval foundation  

---

## 🧠 System Architecture

User Input / Query
↓
Retriever (FAISS)
↓
cRAG Evaluator
↓
Decision Engine
↙ ↘
Retry Generate Invoice


---

## 💰 Tariff Rules

| Room Type | Price per Day |
|-----------|--------------|
| Standard | ₹500 |
| Deluxe | ₹1000 |
| Suite | ₹2000 |

Billing is calculated based on stay duration.

---

## 🛠 Tech Stack

- Python  
- Streamlit  
- FAISS  
- Sentence Transformers  
- LangChain (community modules)

---

## 📂 Project Structure

cRAG_hotel_invoice_generator/
│
├── app.py # Streamlit UI
├── main.py # pipeline runner
├── retriever.py # FAISS search
├── crag.py # quality evaluation & retry logic
├── invoice_generator.py # billing & formatting
├── index_builder.py # builds vector DB
│
├── data/ # sample hotel data
├── faiss_index/ # generated index (ignored)
├── venv/ # virtual environment (ignored)


---

## ▶️ How to Run

### 1. Clone repo
git clone https://github.com/YOUR_USERNAME/cRAG_hotel_invoice_generator.git
cd cRAG_hotel_invoice_generator


### 2. Create environment
python -m venv venv


Activate:

Windows:
venv\Scripts\activate


Mac/Linux:
source venv/bin/activate


### 3. Install dependencies
pip install streamlit langchain-community sentence-transformers faiss-cpu


### 4. Run app
streamlit run app.py


---

## 🎯 What this project proves

This system showcases:

✔ AI-assisted financial workflows  
✔ automated validation before billing  
✔ reduction of manual errors  
✔ scalable SaaS-ready architecture  

---

## 🚀 Future Improvements

- PDF invoice download  
- PMS/database integration  
- multi-property management  
- invoice history  
- authentication  
- analytics dashboard  
- LLM-based smart evaluator  

---

## 👨‍💻 Author

**Senthilkumar**  
Building SaaS products for operational intelligence.

---

## ⭐ If you like this project

Give it a star on GitHub ⭐
