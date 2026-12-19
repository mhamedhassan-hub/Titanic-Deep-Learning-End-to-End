# Titanic Survival Prediction

A FastAPI service that predicts whether Titanic passengers survived using a trained artificial neural network.

## Features

- Batch passenger survival predictions
- API-key authentication
- Trained TensorFlow model and preprocessing pipeline
- Interactive Swagger documentation at `/docs`

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirments.txt
```

Copy `.env.example` to `.env` and set `API_SECRET_KEY`.

## Run

```bash
uvicorn main:app --reload
```

Send requests to `POST /classify` with the `X-API-Key` header. The request body is a JSON list containing `passenger_id`, `age`, `fare`, `sex`, `embarked`, `parch`, `sibsp`, and `pclass`.

## Course Note

This project was created as an application from the [AI Engineering Bootcamp: From Beginner to Expert [Arabic]](https://www.udemy.com/course/ai-engineering-bootcamp-from-beginner-to-expert-arabic/) course.