# Cyberbullying & Toxic Comment Filter

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-NLP-orange?logo=scikit-learn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-FF4B4B?logo=streamlit&logoColor=white)

A deployed Natural Language Processing (NLP) web application built with **Python**, **Scikit-Learn**, **TF-IDF**, and **Streamlit** to detect and filter cyberbullying and toxic comments in real time. 

Developed during the **6-Week Virtual Internship in Artificial Intelligence & Machine Learning** organized by **AICTE** and **Edunet Foundation** in collaboration with **IBM SkillsBuild**, this project automates online content moderation by identifying abusive, offensive, and harmful language before it impacts users.

---

## Key Features

- **Real-Time Toxicity Classification:** Instantly evaluates user-entered text or social media comments to classify whether the content is toxic or safe.
- **TF-IDF Feature Extraction:** Converts raw text into weighted numerical representations using Term Frequency–Inverse Document Frequency (TF-IDF) vectorization to capture key contextual and n-gram patterns.
- **Lightweight Supervised ML Pipeline:** Powered by a trained Scikit-Learn classification model optimized for fast, low-latency inference.
- **Interactive Streamlit Web App:** Clean, browser-based interface for testing individual comments, viewing prediction confidence, and demonstrating automated moderation workflows.

---

## How It Works (NLP Pipeline)

1. **Text Preprocessing:** Cleans raw input text by normalizing case, removing URLs, punctuation, special characters, and stopwords, and applying tokenization/lemmatization.
2. **Feature Vectorization:** Transforms cleaned text into numerical feature vectors using a fitted **TF-IDF Vectorizer**.
3. **Model Inference:** Passes the vectorized representation to the serialized **Scikit-Learn** classifier to predict toxicity labels.
4. **Result Display:** Renders clear moderation feedback directly inside the **Streamlit** dashboard.

---

## Tech Stack

- **Programming Language:** Python
- **Machine Learning & NLP:** Scikit-Learn, TF-IDF Vectorizer, Pandas, NumPy
- **Frontend & Deployment:** Streamlit
- **Model Serialization:** Pickle / Joblib

---

## Project Structure

```text
Cyberbullying-Toxic-Comment-Filter/
├── app.py                  # Main Streamlit web application
├── model/
│   ├── classifier.pkl      # Trained Scikit-Learn toxicity classification model
│   └── tfidf_vectorizer.pkl# Fitted TF-IDF vectorizer
├── notebooks/
│   └── training.ipynb      # Data preprocessing, model training, and evaluation
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## Getting Started

### Prerequisites
- Python 3.9 or higher
- `pip` package manager

### Installation & Local Setup

1. **Navigate to the project directory:**
   ```bash
   cd Cyberbullying-Toxic-Comment-Filter
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install required dependencies:**
   ```bash
