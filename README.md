# Customer Churn Prediction System

An end-to-end Machine Learning project developed in Python to predict whether a customer will churn (cancel their subscription) based on their demographic and billing data. This project demonstrates data generation, exploratory data analysis (EDA), data preprocessing, and model training using a Random Forest Classifier.

## 🚀 Features
* **Synthetic Data Generation:** Created a realistic dataset of 1,000 customers using `NumPy`.
* **Exploratory Data Analysis (EDA):** Visualized data distributions and class imbalances using `Seaborn` and `Matplotlib`.
* **Data Preprocessing:** Cleaned datasets, dropped non-informative columns, and mapped categorical text into numerical values.
* **Machine Learning Pipeline:** Implemented a `Random Forest Classifier` with `Scikit-learn` to train and evaluate the predictive model.

## 🛠️ Tech Stack & Libraries
* **Language:** Python
* **IDE:** VS Code (Jupyter Notebooks)
* **Libraries:** Pandas, NumPy, Scikit-learn, Seaborn, Matplotlib

## 📊 Project Structure
```text
├── customer_data.csv       # The generated dataset used for training
├── churn_analysis.ipynb    # Main Jupyter Notebook containing the full pipeline
└── README.md               # Project documentation
```

## 📈 Key Technical Insights Learned
* **Class Imbalance:** Discovered how uneven target distributions affect standard metrics like Recall and F1-score.
* **Deterministic Randomness:** Applied `random_state` and `seed` configurations to guarantee exact reproducible results across different environments.
* **Feature Engineering:** Mastered categorical encoding and dropping unneeded identifiers (`CustomerID`) to optimize model performance.

## 💻 How to Run the Project
1. Clone the repository:
   ```bash
   git clone  https://github.com/AlaaAlbediry/Customer-Churn-Prediction-System
   ```
2. Install dependencies:
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn
   ```
3. Open `churn_analysis.ipynb` in **VS Code** and run all cells.
