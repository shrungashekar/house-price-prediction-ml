# 🏠 House Price Prediction using Machine Learning

A Machine Learning project that predicts house prices based on property characteristics such as living area, number of bedrooms, bathrooms, location, construction grade, and house age.

The project implements and compares Linear Regression and Random Forest Regression, and provides an interactive prediction interface using Streamlit.

## 📌 Project Overview

The objective of this project is to build a regression model capable of estimating house prices using historical housing data.

The project covers the complete Machine Learning workflow, from data exploration and preprocessing to model training, evaluation, and deployment through a Streamlit web application.

## 📂 Dataset

- **Dataset:** King County House Sales Dataset
- **Source:** [King County House Sales Dataset](https://github.com/Shreyas3108/house-price-prediction)
- **Initial records:** 21,613
- **Target variable:** `price`
- **Currency:** US Dollars (USD)

The dataset contains historical house sales information from King County, Washington, USA.

## ⚙️ Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Google Colab
- Git and GitHub
- Git LFS

## 🔍 Project Workflow

1. **Data Loading:** Loaded the housing dataset and explored its structure.
2. **Data Cleaning:** Checked for missing values and duplicates and removed an anomalous record with 33 bedrooms.
3. **Exploratory Data Analysis:** Studied relationships between house prices, living area, bedrooms, and house age using visualizations.
4. **Feature Engineering:** Created a new feature called `house_age` using the sale year and construction year.
5. **Model Training:** Trained Linear Regression and Random Forest Regression models.
6. **Model Evaluation:** Compared both models using MAE, MSE, RMSE, and R² score.
7. **Deployment:** Built an interactive Streamlit application for house price predictions.

## 🤖 Machine Learning Models

Two regression algorithms were implemented:

### 1. Linear Regression

Used as the baseline model to understand the relationship between property features and house prices.

### 2. Random Forest Regression

An ensemble learning algorithm that combines predictions from multiple decision trees. It achieved better performance than Linear Regression on the test dataset.

## 📊 Model Performance

The models were evaluated using an 80:20 train-test split.

| Evaluation Metric | Linear Regression | Random Forest |
|---|---:|---:|
| MAE | $148,196.37 | $73,245.15 |
| MSE | 60,214,849,998.19 | 21,728,698,014.06 |
| RMSE | $245,387.14 | $147,406.57 |
| R² Score | 0.5988 | 0.8552 |

**Result:** Random Forest Regression performed better on the held-out test set, achieving an R² score of approximately 85.52%.

## 📈 Feature Importance

The Random Forest model identified the following as its five most influential features:

1. Grade
2. Living Area (`sqft_living`)
3. Latitude (`lat`)
4. Longitude (`long`)
5. House Age (`house_age`)

These values represent model-specific feature importance, not proof of causation.

## 🖥️ Streamlit Application

An interactive web application was developed to allow users to enter house details and receive an estimated price.

The application uses the trained Random Forest model and its corresponding feature configuration.

### Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/shrungashekar/house-price-prediction-ml.git
cd house-price-prediction-ml
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Run the Streamlit application**

```bash
streamlit run app.py
```

The application will open in your browser.

**Note:** The following files must be available in the project directory:

- `house_price_model.pkl`
- `house_price_features.pkl`

The trained model is stored using Git LFS.

## 📁 Project Structure

```text
House-Price-Prediction/
│
├── app.py
├── House_Price_Prediction.ipynb
├── house_price_model.pkl
├── house_price_features.pkl
├── requirements.txt
├── .gitattributes
└── README.md
```

## ⚠️ Limitations

- The dataset represents historical house sales in King County, Washington, USA.
- Predictions are based on patterns learned from this dataset and should not be interpreted as actual market valuations.
- The model is not trained on Indian housing market data and should not be used to estimate Mysuru or other Indian property prices.
- Model performance on the test dataset does not guarantee the same accuracy on unseen real-world markets.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Data preprocessing and exploratory data analysis.
- Feature engineering and regression algorithms.
- Training and evaluating Machine Learning models.
- Understanding model performance metrics.
- Saving and loading trained models using Joblib.
- Building interactive ML applications with Streamlit.
- Managing project files and version control using Git and GitHub.

## 👨‍💻 Author

**Shrunga Shekar**

GitHub: [@shrungashekar](https://github.com/shrungashekar)

---

*Built as a hands-on Machine Learning project to explore regression, model evaluation, and deployment.*
