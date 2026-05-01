import mlflow
import mlflow.sklearn

from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score


def main():
    mlflow.set_tracking_uri("http://localhost:5000")
    mlflow.set_experiment("local-first-mlops-demo")

    data = load_diabetes()
    X = data.data
    y = data.target

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = LinearRegression()

    with mlflow.start_run(run_name="linear-regression-baseline"):
        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        mse = mean_squared_error(y_test, predictions)
        r2 = r2_score(y_test, predictions)

        mlflow.log_param("model_type", "LinearRegression")
        mlflow.log_param("test_size", 0.2)
        mlflow.log_param("random_state", 42)

        mlflow.log_metric("mse", mse)
        mlflow.log_metric("r2_score", r2)

        mlflow.sklearn.log_model(
            sk_model=model,
            name="diabetes-linear-regression-model"
        )

        print("Training completed successfully")
        print(f"MSE: {mse}")
        print(f"R2 Score: {r2}")


if __name__ == "__main__":
    main()
