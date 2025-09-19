# CORD-19 Research Explorer 📊

This project explores the **CORD-19 dataset** of COVID-19 research papers and provides an **interactive Streamlit web app** for visualization.

---

## 📌 Features
- Load and clean CORD-19 metadata
- Analyze publication trends over time
- Identify top journals publishing COVID-19 research
- Generate word clouds from paper titles
- Interactive Streamlit app with filters

---

## 🗂️ Project Structure

```
Frameworks_Assignment/
│── app/
│ └── app.py # Streamlit application
│── notebooks/
│ └── analysis.ipynb # Data analysis and exploration
│ └── data/
│ └── metadata_sample.csv # Small sample (included in repo)
│ └── metadata.csv # Full dataset (ignored via .gitignore)
│── requirements.txt
│── README.md
│── .gitignore

```


---

## ⚙️ Installation

1. Clone this repo:
   ```bash
   git clone https://github.com/yourusername/Frameworks_Assignment.git
   cd Frameworks_Assignment


## Install dependencies

pip install -r requirements.txt

## ▶️ Usage

Run Jupyter Notebook

jupyter notebook notebooks/analysis.ipynb

Run Streamlit App
streamlit run app/app.py

## Dataset

Full metadata.csv (1.6GB) from CORD-19 on Kaggle [https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge]

metadata_sample.csv (5000 rows) is included in this repo for demonstration.

