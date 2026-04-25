# 🌍 Earthquake Magnitude Prediction System

An end-to-end Machine Learning project that predicts earthquake magnitude using geological and environmental features. The system includes data preprocessing, model comparison, and a modern Streamlit web application.

---

## 🚀 Features

* 📊 Data preprocessing on real-world dataset (19,000+ records)
* 🔍 Feature selection using correlation heatmap
* 🤖 Model comparison:

  * Linear Regression
  * Decision Tree
  * Random Forest (Best Model)
* 📈 Performance evaluation using R² Score & RMSE
* 💾 Model saving using Joblib
* 🌐 Interactive Streamlit UI for predictions

---

## 🧠 Tech Stack

* **Languages:** Python
* **Libraries:** Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn
* **Deployment/UI:** Streamlit

---

## 📂 Project Structure

```
earthquake-prediction/
│── earthquake_data.csv
│── earthquake_prediction.ipynb
│── app.py
│── earthquake_model.pkl
│── scaler.pkl
│── lr_model.pkl
│── dt_model.pkl
│── README.md
```

---

## 📊 Dataset Features

The dataset contains seismic and environmental data such as:

* Latitude & Longitude
* Depth (km)
* Crustal Stress Index
* Himalayan Proximity
* Fault Proximity
* Historical earthquake patterns

👉 Only **6 important features** were selected for better performance.

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/earthquake-prediction.git
cd earthquake-prediction
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

*(or manually install: pandas, numpy, scikit-learn, matplotlib, seaborn, streamlit)*

---

### 3️⃣ Run Jupyter Notebook

```bash
jupyter notebook
```

Run `earthquake_prediction.ipynb` to:

* preprocess data
* train models
* compare performance
* save best model

---

### 4️⃣ Run Streamlit App

```bash
streamlit run app.py
```

---

## 📈 Model Performance

| Model             | R² Score | RMSE   |
| ----------------- | -------- | ------ |
| Linear Regression | Low      | High   |
| Decision Tree     | Negative | Worst  |
| Random Forest     | Best     | Lowest |

👉 **Random Forest was selected as the final model**

---

## 🌐 Streamlit UI

* Clean modern interface
* User-friendly input sliders
* Real-time prediction
* Earthquake intensity classification

---

## 📌 How It Works

1. User inputs geological parameters
2. Data is scaled using trained scaler
3. Model predicts earthquake magnitude
4. Output is displayed with interpretation

---

## 💡 Future Improvements

* 📈 Hyperparameter tuning (GridSearchCV)
* ⚡ Use XGBoost for better accuracy
* 🌍 Add map visualization
* 🔗 Integrate real-time earthquake API
* ☁️ Deploy on cloud (Streamlit Cloud / AWS)

---

## 📸 Screenshots

![Screenshot](ss.png)

---

## 🙌 Author

**Rajnish Kumar | Ashish Kumar | Ravi Ranjan**

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share it!

---
