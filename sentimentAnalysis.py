
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import nltk
import re

from nltk.corpus import stopwords
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

# Download Stopwords
nltk.download('stopwords', quiet=True)

# Step 1: Load Data
st.title("Sentiment Analysis - Logistic Regression")
st.header("Step 1: Load and Display Data")

uploaded_file = st.file_uploader("Upload CSV file", type="csv")

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)
    st.dataframe(df.head(7))

    # Step 2: Preprocess Text
    st.header("Step 2: Text Preprocessing")

    stop_words = set(stopwords.words('english'))

    def preprocess_text(text):
        text = text.lower()
        text = re.sub(r'<.*?>', '', text)
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        tokens = text.split()
        tokens = [word for word in tokens if word not in stop_words]
        return ' '.join(tokens)

    df['cleaned_text'] = df['text'].fillna('').apply(preprocess_text)

    st.write(df[['text', 'cleaned_text']].head())

    # Step 3: Convert Text into Numbers
    st.header("Step 3: Count Vectorization")

    vectorizer = CountVectorizer(binary=True)
    X = vectorizer.fit_transform(df['cleaned_text'])

    y = df['label'].apply(lambda x: 1 if str(x).strip() == '1' else 0)

    st.write("Matrix Shape:", X.shape)

    # Step 4: Split Data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    st.write("Training Data:", X_train.shape)
    st.write("Testing Data:", X_test.shape)

    # Step 5: Train Model
    st.header("Step 4: Train Logistic Regression Model")

    model = LogisticRegression()
    model.fit(X_train, y_train)

    st.success("Model Trained Successfully!")

    # Step 6: Check Accuracy
    st.header("Step 5: Model Accuracy")

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    st.write("Accuracy:", accuracy * 100, "%")

    cm = confusion_matrix(y_test, y_pred)

    st.write("Confusion Matrix:")
    st.write(cm)

    # Step 7: Predict Sentiment
    st.header("Step 6: Predict Sentiment")

    input_text = st.text_area("Enter Your Text:")

    if st.button("Predict"):
        if input_text.strip() != "":
            cleaned = preprocess_text(input_text)
            vectorized = vectorizer.transform([cleaned])

            prediction = model.predict(vectorized)[0]

            if prediction == 1:
                st.success("Predicted Label: 1")
            else:
                st.error("Predicted Label: 0")
        else:
            st.warning("Please enter some text.")
