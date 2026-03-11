
# House Price Prediction using Random Forest

## Project Overview
This project predicts house prices using the **Random Forest Regression** algorithm.  
The model is trained on the **California Housing dataset** provided by `sklearn`.

The goal of this project is to demonstrate a complete **Machine Learning pipeline**, including:

- Data loading
- Train-test splitting
- Model training
- Model evaluation
- Feature importance analysis

---

## Dataset
The dataset used in this project is the **California Housing Dataset** from `sklearn.datasets`.

Features include:

- Median income
- House age
- Average rooms
- Average bedrooms
- Population
- Households
- Latitude
- Longitude

Target variable:
- **Median house value**

---

## Project Structure

```

house-price-prediction/
│
├── data/                # Data related files
├── notebooks/           # Jupyter notebooks for exploration
├── src/                 # Source code
│   └── data_loader.py   # Dataset loading script
│
├── main.py              # Main training and evaluation script
├── .gitignore
├── README.md

```

---

## Installation

Clone the repository:

```

git clone [https://github.com/Ritesh78s/house-price-prediction-random-forest.git](https://github.com/Ritesh78s/house-price-prediction-random-forest.git)

```

Navigate to the project folder:

```

cd house-price-prediction

```

Create virtual environment:

```

python -m venv venv

```

Activate environment:

Windows:

```

venv\Scripts\activate

```

Install dependencies:

```

pip install pandas scikit-learn numpy matplotlib

```

---

## Model Used

Algorithm:

**Random Forest Regressor**

Advantages:
- Handles non-linear data well
- Reduces overfitting
- Works well with tabular datasets

Parameters used:

```

RandomForestRegressor(
n_estimators=100,
random_state=42
)

```

---

## Model Evaluation

The model is evaluated using the following metrics:

- **MAE (Mean Absolute Error)**
- **MSE (Mean Squared Error)**
- **R² Score**

Example output:

```

MAE: 0.32
MSE: 0.25
R2 Score: 0.81

```

---

## How to Run the Project

Run the training script:

```

python main.py

```

This will:
1. Load the dataset
2. Split data into train/test sets
3. Train the Random Forest model
4. Evaluate model performance

---

## Future Improvements

Possible enhancements:

- Hyperparameter tuning using GridSearchCV
- Feature importance visualization
- Model deployment using Streamlit
- Saving trained models with joblib

---

## Author

**Ritesh Jha**

Aspiring Data Scientist interested in:
- Machine Learning
- Data Analysis
- AI Applications

git add README.md
git commit -m "Added project README"
git push
```

