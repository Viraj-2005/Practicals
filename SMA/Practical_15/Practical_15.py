import pandas as pd
import nltk
import matplotlib.pyplot as plt
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download('vader_lexicon')

df = pd.DataFrame({
    'text' : [
        'I love this product!',
        'The service is excellent.',
        'This is a terrible experience.',
        'The update is very slow.',
        'The workshop start tomorrow'
    ]
})

df = df.drop_duplicates()
df['text'] = df['text'].fillna("").str.strip()

sia = SentimentIntensityAnalyzer()

def get_sentiment(text):
    score = sia.polarity_scores(text)['compound']
    if score >= 0.05:
        return "Positive"
    if score <= -0.05:
        return "Negative"
    return "Neutral"

df['sentiment'] = df['text'].apply(get_sentiment)

print(df)
print("\nSentiment Counts: ")
print(df['sentiment'].value_counts())

df.to_csv("sentiment_result.csv", index=False)

plt.figure(figsize=(7, 4))
df['sentiment'].value_counts().plot(kind='bar')
plt.title("Social Media Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Number of Posts")
plt.tight_layout()
plt.show()