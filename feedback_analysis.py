import pandas as pd

# dataset downloaded
df = pd.read_csv("sentiment_analysis/feedback_data.csv")

positive_words = ["amazing", "great", "fast", "satisfied", "perfectly"]
negative_words = ["bad", "slow", "crashes"]

def classify_sentiment(text):
    text = text.lower()
    if any(word in text for word in positive_words):
        return "Positive"
    elif any(word in text for word in negative_words):
        return "Negative"
    else:
        return "Neutral"

df["Sentiment"] = df["Review"].apply(classify_sentiment)

# Calculation
sentiment_counts = df["Sentiment"].value_counts()

print("Sentiment Classification Results:")
print(df)

print("\nSentiment Distribution:")
print(sentiment_counts)