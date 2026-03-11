from src.data_loader import load_data
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import pickle


def main():

    # 1️⃣ Load dataset
    X, y = load_data()

    # 2️⃣ Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42
    )

    # 3️⃣ Create model
    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    # 4️⃣ Train model
    model.fit(X_train, y_train)

    # Save trained model
    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)

    # 5️⃣ Make predictions
    y_pred = model.predict(X_test)

    # 6️⃣ Evaluate model
    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print("MAE:", mae)
    print("MSE:", mse)
    print("R2 Score:", r2)


if __name__ == "__main__":
    main()