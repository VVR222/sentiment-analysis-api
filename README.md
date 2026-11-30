# Sentiment Analysis API

A Sentiment Analysis API built using FastAPI and PyTorch.

## Overview

This project predicts whether a review is Positive or Negative using an LSTM-based sentiment analysis model.

The API accepts a review as input and returns the predicted sentiment along with the prediction score.

## Features

- Sentiment Prediction
- FastAPI Backend
- PyTorch LSTM Model
- Automatic API Documentation
- Swagger UI Support
- JSON Responses

## Technologies Used

- Python
- FastAPI
- PyTorch
- Uvicorn

## Project Structure

```text
SentimentAPIUpload/
│
├── sentiment_api.py
└── README.md
```

## Run the Project

Start the FastAPI server:

```bash
uvicorn sentiment_api:app --reload
```

The server will run at:

```text
http://127.0.0.1:8000
```

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

## API Endpoint

Endpoint:

```text
/predict/{review}
```

Example:

```text
/predict/i love this movie
```

## Example Response

```json
{
  "review": "i love this movie",
  "prediction_score": 0.5481,
  "sentiment": "Positive"
}
```

## Learning Outcomes

Through this project, I learned:

- FastAPI
- API Development
- Requests and Responses
- API Testing
- API Documentation
- Git and GitHub Basics
- Model Deployment Concepts

## Author

Vishnu Vardhan Reddy
