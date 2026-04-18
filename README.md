# 🗳️ Election Results Analytics Dashboard

A **premium multi-page analytics dashboard** built using **Streamlit** to analyze **Lok Sabha 2019 election data**.

This project provides deep insights into:
- Party performance
- Candidate demographics
- State-wise results
- Winning patterns

---

## 🚀 Features

- 📊 **Party Analysis**
  - Top parties by seats
  - Vote share distribution
  - Party-wise performance metrics

- 👤 **Candidate Insights**
  - Gender distribution
  - Education analysis
  - Age trends
  - Top candidates by votes

- 📍 **State Explorer**
  - State-wise winners
  - Constituency-level insights
  - Party dominance per state

- 🏆 **Winning Patterns**
  - Criminal cases vs winning
  - Vote trends
  - Candidate behavior patterns

- 🎨 **Premium UI**
  - Dark modern dashboard design
  - Fixed sidebar navigation
  - Multi-page structure
  - Interactive charts (Plotly)

---

## 🧠 Tech Stack

- **Python**
- **Streamlit**
- **Pandas**
- **Plotly**
- **NumPy**

---

## 📁 Project Structure
Election-Results-Analytics/
│
├── data/
│ ├── Lok Sabha 2019.csv
│ └── cleaned_lok_sabha_2019.csv
│
├── preprocessing/
│ └── preprocess.py
│
├── pages/
│ ├── 1_Party_Analysis.py
│ ├── 2_Candidate_Insights.py
│ ├── 3_State_Explorer.py
│ └── 4_Winning_Patterns.py
│
├── app.py
├── main.py
├── requirements.txt
└── README.md


---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Faizan-Sheikh159/Election-Results-Analytics.git
cd Election-Results-Analytics
```

### 2️⃣ Create virtual environment
- python -m venv venv
- venv\Scripts\activate   # Windows

### 3️⃣ Install dependencies
- pip install -r requirements.txt

### 4️⃣ Run preprocessing
- python main.py

### 5️⃣ Run the dashboard
- streamlit run app.py


## 📊 Dataset
- Source: Lok Sabha 2019 Election Data
- Contains:
- Candidate details
- Party affiliation
- Votes
- State & constituency info

## 📸 Screenshots

### 🏠 Dashboard Overview
![Dashboard](images/dashboard.png)
### 📊 Party Analysis
![Party Analysis](images/party_analysis.png)
### 👤 Candidate Insights
![Candidate Insights](images/candidate_insights.png)

## 🎯 Key Highlights
- Multi-page dashboard (not single scroll UI)
- Industry-style UI design
- Clean modular structure
- Real-world dataset usage
- Strong portfolio project for Data Science / AI roles

## 🔥 Future Improvements
- Add filtering dashboard controls
- Deploy on Streamlit Cloud
- Add ML-based predictions (win probability)
- Add constituency-level maps

📌 Author
Faizan Sheikh
🔗 GitHub: https://github.com/Faizan-Sheikh159

⭐ If you like this project

Give it a ⭐ on GitHub and share it!

