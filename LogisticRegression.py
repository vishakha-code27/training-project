import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix

# Step 1: Load Data
st.title("Logistic Regression - Purchase Prediction")
st.header("Step 1: Load and Display Data")

uploaded_file = st.file_uploader("Upload CSV file", type="csv")

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.dataframe(data)

    # Step 2: Visualize Data
    st.header("Step 2: Visualize Data")

    fig, ax = plt.subplots()
    ax.scatter(data["Age"], data["EstimatedSalary"], c=data["Purchased"])
    ax.set_xlabel("Age")
    ax.set_ylabel("Estimated Salary")
    ax.set_title("Age vs Estimated Salary")
    st.pyplot(fig)

    # Step 3: Select X and Y
    st.header("Step 3: Prepare Data")

    X = data[["Age", "EstimatedSalary"]]
    y = data["Purchased"]

    # Step 4: Split Data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=0
    )

    # Step 5: Feature Scaling
    sc = StandardScaler()
    X_train = sc.fit_transform(X_train)
    X_test = sc.transform(X_test)

    # Step 6: Train Model
    st.header("Step 4: Train Logistic Regression Model")

    classifier = LogisticRegression(random_state=0)
    classifier.fit(X_train, y_train)

    st.success("Model Trained Successfully!")

    # Step 7: Check Accuracy
    st.header("Step 5: Model Accuracy")

    y_pred = classifier.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    st.write("Accuracy:", accuracy * 100, "%")

    cm = confusion_matrix(y_test, y_pred)
    st.write("Confusion Matrix:")
    st.write(cm)

    # Step 8: Make Predictions
    st.header("Step 6: Predict Purchase")

    age = st.number_input("Enter Your Age:", min_value=1, max_value=100)
    salary = st.number_input("Enter Your Estimated Salary:", min_value=0)

    if st.button("Predict"):
        result = classifier.predict(sc.transform([[age, salary]]))

        if result[0] == 0:
            st.error("Customer will NOT purchase.")
        else:
            st.success("Customer will purchase!")