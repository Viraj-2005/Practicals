from sklearn.feature_extraction.text import TfidfVectorizer

documents = [
    'cloud computing is useful',
    'cloud computing is scalable'
    'data analytics is useful'
]

vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform(documents)

print("Features: ")
print(vectorizer.get_feature_names_out())

print("TF-TDF Matrix: ")
print(matrix.toarray())

