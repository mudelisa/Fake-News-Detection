# Fake News Detection

A web app that predicts whether a Turkish news article is real or fake, using an LSTM neural network. I built it as my graduation project.

The interface and the news articles are in Turkish.

| Real news | Fake news |
|---|---|
| ![Result for a real article](docs/dogru-haber.png) | ![Result for a fake article](docs/sahte-haber.png) |

## Features

- **Check by text:** Paste a news article and see the prediction.
- **Check by link:** Enter the address of an article and the app extracts the text from the page.

For best results, enter the full text of the article. The result is a model prediction, not a definitive fact check.

## How it works

1. The text is converted to lowercase, then punctuation, numbers, links and stop words are removed.
2. Word2Vec turns the words into 200-dimensional vectors.
3. The LSTM network reads the text and returns a score between 0 and 1. Scores above 0.5 are classified as real, the rest as fake.

## Results

After removing duplicates, 2,129 articles remained. 20% of them (426 articles) were kept for testing.

| Accuracy | Precision (real news) | Recall (real news) | F1 (real news) |
|---|---|---|---|
| 93% | 94% | 93% | 94% |

## Files

| File | Purpose |
|---|---|
| `server.py` | Flask server, text extraction from links |
| `ai/trainer.py` | Data cleaning, model training and evaluation |
| `ai/prediction.py` | Predictions with the trained model |
| `templates/`, `static/` | Web interface |

## Technologies

Python, TensorFlow/Keras, Gensim, NLTK, scikit-learn, Pandas, Flask, BeautifulSoup, HTML, CSS, JavaScript

## Running the app

Use Python 3.11. The trained model and the dataset are not included in this repository; both belong in the `ai/` folder.

1. Install the libraries:

   ```bash
   pip install -r requirements.txt
   ```

2. Save a dataset with the columns `Body` (article text) and `Label` (1 real, 0 fake) as `ai/dataset.csv`.
3. Train the model:

   ```bash
   python ai/trainer.py
   ```

4. Start the server and open http://127.0.0.1:5000:

   ```bash
   python server.py
   ```
