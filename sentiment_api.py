from fastapi import FastAPI
import torch
import torch.nn as nn

app = FastAPI()
vocab = {
    'i': 1,
    'love': 2,
    'this': 3,
    'movie': 4,
    'film': 5,
    'is': 6,
    'amazing': 7,
    'really': 8,
    'enjoyed': 9,
    'it': 10,
    'terrible': 11,
    'hate': 12,
    'worst': 13,
    'ever': 14
}
class SentimentLSTM(nn.Module):
    def __init__(self):
        super().__init__()
        self.embedding = nn.Embedding(
            len(vocab)+1,
            16
        )
        self.lstm = nn.LSTM(
            16,
            32,
            batch_first=True
        )
        self.fc = nn.Linear(
            32,
            1
        )
        self.sigmoid = nn.Sigmoid()
    def forward(self,x):
        x = self.embedding(x)
        output,(hidden,cell) = self.lstm(x)
        x = self.fc(hidden[-1])
        x = self.sigmoid(x)
        return x
model = SentimentLSTM()
model.load_state_dict(
    torch.load(
        r"C:\Users\VISHNU VARDHAN REDDY\OneDrive\Desktop\VVR\PyCharmMiscProject\Machine Learning Algorithms\data\SentimentAnalayisApp\sentiment_model.pth"
    )
)
model.eval()
@app.get("/")
def home():
    return {"message": "Sentiment Analysis API Running"}
@app.get("/predict/{review}")
def predict(review: str):
    review = review.lower()
    review = review.replace("excellent", "amazing")
    review = review.replace("good", "amazing")
    review = review.replace("great", "amazing")
    review = review.replace("awesome", "amazing")
    words = review.split()
    tokens = []
    for word in words:
        tokens.append(vocab.get(word, 0))
    input_tensor = torch.tensor([tokens])
    with torch.no_grad():
        prediction = model(input_tensor)
    score = prediction.item()
    if score > 0.5:
        sentiment = "Positive"
    else:
        sentiment = "Negative"
    return {
        "review": review,
        "prediction_score": round(score, 4),
        "sentiment": sentiment
    }