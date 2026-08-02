"""
matcher.py
Handles NLP preprocessing and FAQ matching for Crakker.

Approach:
1. Preprocess text: lowercase, remove punctuation, tokenize, remove stopwords, lemmatize.
2. Vectorize all FAQ questions + the user's query using TF-IDF.
3. Compute cosine similarity between the query and every FAQ question.
4. Return the answer for the best match if it's above a confidence threshold.
"""

import re
import string

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from faq_data import FAQ_PAIRS


def _ensure_nltk_data():
    """Download required NLTK corpora on first run if not already present."""
    resources = [
        ("tokenizers/punkt", "punkt"),
        ("tokenizers/punkt_tab", "punkt_tab"),
        ("corpora/stopwords", "stopwords"),
        ("corpora/wordnet", "wordnet"),
        ("corpora/omw-1.4", "omw-1.4"),
    ]
    for path, pkg in resources:
        try:
            nltk.data.find(path)
        except LookupError:
            try:
                nltk.download(pkg, quiet=True)
            except Exception:
                pass  # fall back gracefully; preprocessing will still work reasonably


_ensure_nltk_data()

_lemmatizer = WordNetLemmatizer()
try:
    _stopwords = set(stopwords.words("english"))
except LookupError:
    _stopwords = set()  # fallback if download failed


def preprocess(text: str) -> str:
    """Lowercase, strip punctuation, tokenize, remove stopwords, and lemmatize."""
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    try:
        tokens = word_tokenize(text)
    except LookupError:
        tokens = text.split()

    tokens = [t for t in tokens if t not in _stopwords and t.strip()]
    tokens = [_lemmatizer.lemmatize(t) for t in tokens]
    return " ".join(tokens)


class FAQMatcher:
    """Matches user queries against a fixed set of FAQ pairs using TF-IDF + cosine similarity."""

    CONFIDENCE_THRESHOLD = 0.25

    FALLBACK_RESPONSES = [
        "I don't have an answer for that one yet — try asking something else, or rephrase it!",
        "Hmm, I'm not sure about that. Could you rephrase your question?",
        "That's outside what I currently know. Try asking me something else!",
    ]

    def __init__(self, faq_pairs=None):
        self.faq_pairs = faq_pairs or FAQ_PAIRS
        self.questions = [q for q, _ in self.faq_pairs]
        self.answers = [a for _, a in self.faq_pairs]

        self.processed_questions = [preprocess(q) for q in self.questions]

        self.vectorizer = TfidfVectorizer()
        self.question_vectors = self.vectorizer.fit_transform(self.processed_questions)

    def get_response(self, user_query: str) -> str:
        if not user_query.strip():
            return "Please type a question!"

        processed_query = preprocess(user_query)
        if not processed_query.strip():
            return self._fallback()

        query_vector = self.vectorizer.transform([processed_query])
        similarities = cosine_similarity(query_vector, self.question_vectors)[0]

        best_idx = similarities.argmax()
        best_score = similarities[best_idx]

        if best_score >= self.CONFIDENCE_THRESHOLD:
            return self.answers[best_idx]
        return self._fallback()

    def _fallback(self) -> str:
        import random

        return random.choice(self.FALLBACK_RESPONSES)