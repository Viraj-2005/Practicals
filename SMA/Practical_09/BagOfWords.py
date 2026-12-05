from sklearn.feature_extraction.text import CountVectorizer

documents = [
    "cloud computing is useful",
    "cloud computing is scalable",
    "data analytics is useful"
]

vectorizer = CountVectorizer()
matrix = vectorizer.fit_transform(documents)

print("Voacbulary: ")
print(vectorizer.get_feature_names_out())

print("Bag of Words: ")
print(matrix.toarray())
