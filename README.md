# 📊 Real-Time Social Pulse Analyzer

A **production-grade, real-time sentiment intelligence platform** that ingests live social and news data, performs **global sentiment analysis, aspect-based sentiment analysis (ABSA), geo-level aggregation**, detects trends and anomalies, and visualizes everything on a **live dashboard**.

This project is designed to reflect **industry-style NLP + streaming system design**, not a simple batch ML experiment.

---

## 🚀 Overview

The system answers three core questions in real time:

• **What are people feeling?** → Global sentiment  
• **What exactly are they talking about?** → Aspect-based sentiment (battery, price, camera, etc.)  
• **Where is it happening?** → Geo-level sentiment aggregation  

The entire pipeline runs on a **streaming architecture**, simulating real-world social intelligence systems.

---

## 🧠 Key Features

### NLP & Machine Learning
• Text preprocessing and normalization  
• TF-IDF + Logistic Regression baseline model  
• LSTM-based deep learning sentiment model  
• Weak supervision for automatic labeling  
• Aspect-Based Sentiment Analysis (ABSA)  

### Streaming Intelligence
• Producer–consumer architecture  
• Simulated real-time data ingestion  
• Sliding window aggregation  
• Trend detection  
• Anomaly and spike alerts  

### Geo-Sentiment Analysis
• Location extraction from text  
• Region normalization  
• Geo-wise sentiment aggregation  

### Product Layer
• FastAPI backend exposing live REST APIs  
• Streamlit dashboard with auto-refresh  
• Real-time visualization of sentiment intelligence  

---

## 📁 Project Structure

Real-Time-Social-Pulse-Analyzer/  
analytics/              – Sliding windows, trend & anomaly detection  
backend/                – FastAPI backend & shared state  
dashboard/              – Streamlit dashboard  
geo/                    – Geo extraction & aggregation  
ingestion/              – Data ingestion & merging  
models/  
baseline/           – TF-IDF + Logistic Regression  
deep_learning/      – LSTM sentiment model  
labeling/           – Weak supervision  
aspect_sentiment/   – ABSA logic  
preprocessing/          – Text cleaning pipeline  
scraper/                – Reddit & news scraping  
streaming/              – Producer & consumer  
requirements.txt  
README.md  

---

## 🛠️ Tech Stack

• Language: Python 3.11+  
• NLP: NLTK, scikit-learn, TensorFlow / Keras  
• Streaming: Custom producer–consumer simulation  
• Backend: FastAPI  
• Dashboard: Streamlit  
• Data Handling: Pandas  

---

## ⚙️ Setup & Execution

Clone repository  
git clone https://github.com/<your-username>/Real-Time-Social-Pulse-Analyzer.git  
cd Real-Time-Social-Pulse-Analyzer  

Create virtual environment  
python -m venv venv  
source venv/bin/activate  

Install dependencies  
pip install -r requirements.txt  

---

## ▶️ Running the System

Start backend  
uvicorn backend.app:app --reload  

Start streaming engine  
python -m streaming.run_stream  

Launch dashboard  
streamlit run dashboard/app.py  

Dashboard URL  
http://localhost:8501  

---

## 📊 Dashboard Capabilities

• Global sentiment distribution  
• Aspect-wise sentiment (battery, camera, price, etc.)  
• Geo-level sentiment aggregation  
• Auto-refresh every 5 seconds  

---

## 🚨 Alerts & Intelligence

The system automatically detects:  
• Sudden negative sentiment spikes  
• Sustained negative trends  
• Aspect-specific sentiment failures  
• Region-specific sentiment drops  

---

## 🎯 Why This Project Stands Out

Most sentiment analysis projects:  
• Operate in batch mode  
• Stop at model accuracy  
• Ignore deployment and streaming  

This project:  
• Operates in real time  
• Performs aspect-level reasoning  
• Includes geo intelligence  
• Uses production-style architecture  
• Provides a live dashboard  

---

## 🔮 Future Enhancements

• Dependency-based ABSA using spaCy  
• Kafka / Redis integration  
• Time-series sentiment charts  
• Cloud deployment (AWS / GCP)  
• Authentication and multi-user dashboards  

---

## 👤 Author

Built by **Tarra Sai Sridhar**  
Interested in Data Science, NLP, and real-time systems  

---

## ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub
