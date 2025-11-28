# Sentiment Data Labeler Tool 🚀

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

A **fast and minimal** web app that lets you upload data in **JSON or TEXT Format** and helps you manually label raw text data as **Positive** or **Negative** — for preparing clean datasets for sentiment analysis models.


## ✨ Features

- Upload any text / JSONL file (one sentence per line)
- Clean, distraction-free labeling UI
- Real-time progress saving
- Download **only labeled** data ready for ML training
- Zero setup, runs locally in seconds

## 🚀 Quick Start (30 seconds)

```bash
# 1. Clone the repo
git clone https://github.com/Abdul-Ali-A/sentiment-data-labeler
cd sentiment-labeler

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app

uvicorn main:app --reload
