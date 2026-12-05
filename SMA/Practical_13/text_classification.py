from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

text = [
    "excellent service", "very good product",
    "amazing experience", "happy with the result",
    "bad service", "terrible product",
    "very poor experience", "I dislike this result"
]

labels = [
    "positive", "positive", "positive", "positive",
    "negative", "negative", "negative", "negative"
]

x_train, x_test, y_train, y_test = train_test_split(text, labels, test_size=0.25, random_state=42)

vectorizer = TfidfVectorizer()
x_train_vec = vectorizer.fit_transform(x_train)
x_test_vec = vectorizer.transform(x_test)

model = LogisticRegression()
model.fit(x_train_vec, y_train)

pred = model.predict(x_test_vec)
print(f"Accuracy: {accuracy_score(y_test, pred)}")

new_text = ["excellent product and good service"]
new_vec = vectorizer.transform(new_text)
print(f"Prediction: {model.predict(new_vec)[0]}")
