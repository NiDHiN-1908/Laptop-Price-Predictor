# Laptop Price Predictor

A machine learning project that predicts laptop prices based on various specifications and features.

## 📋 Overview

This project uses machine learning to predict laptop prices based on specifications like RAM, storage, screen size, CPU, GPU, and other features. The model is trained on a dataset of laptops with their specifications and prices.

## 🚀 Features

- **Interactive Web App**: Streamlit-based interface for easy price prediction
- **Multiple ML Models**: Comparison of various regression algorithms
- **Feature Engineering**: Comprehensive preprocessing of laptop specifications
- **Data Visualization**: Exploratory data analysis with insightful plots

## 🛠️ Tech Stack

- **Python** - Core programming language
- **Streamlit** - Web application framework
- **Scikit-learn** - Machine learning algorithms
- **Pandas & NumPy** - Data manipulation
- **Seaborn & Matplotlib** - Data visualization
- **XGBoost** - Gradient boosting algorithm

## 📊 Dataset

The dataset contains information about various laptops including:
- Company (Dell, HP, Lenovo, etc.)
- Type (Notebook, Ultrabook, Gaming, etc.)
- RAM, Storage (HDD/SSD)
- Screen resolution and size
- CPU and GPU specifications
- Operating System
- Weight
- Price

## 🏗️ Project Structure

```
├── app.py                 # Streamlit web application
├── Data/
│   └── laptop_data.csv    # Raw dataset
├── Notebook/
│   ├── Laptop_Price_Preditor.ipynb  # Complete ML pipeline
│   ├── pipe.pkl          # Trained model pipeline
│   └── df.pkl            # Processed dataframe
├── .gitignore            # Git ignore file
└── README.md             # Project documentation
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/laptop-price-predictor.git
cd laptop-price-predictor
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Run the Streamlit app:
```bash
streamlit run app.py
```

## 📈 Model Performance

The project compares multiple regression models:
- Linear Regression
- Ridge/Lasso Regression
- KNN Regression
- Decision Tree
- Random Forest
- Extra Trees
- AdaBoost
- Gradient Boosting
- XGBoost
- Voting Regressor
- **Stacking Regressor** (Best performing model)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

Nidhin - (https://github.com/NiDHiN-1908)

---

⭐ Star this repo if you found it helpful!
