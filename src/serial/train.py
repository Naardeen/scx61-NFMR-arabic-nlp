"""Serial baseline: one process, TF-IDF + 3 classifiers (scikit-learn)."""
import argparse
import sys
import time
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, f1_score
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.normalize import normalize  # noqa: E402
from common.split import is_test  # noqa: E402


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", default="data/sample/sample.csv")
    p.add_argument("--normalize", action="store_true")
    a = p.parse_args()

    start = time.perf_counter()
    df = pd.read_csv(a.data).dropna(subset=["text", "label"])
    test = df["text"].map(is_test)  # split on the RAW text, before normalizing
    if a.normalize:
        df["text"] = df["text"].map(normalize)
    train, held = df[~test], df[test]
    if held.empty or train["label"].nunique() < 2:
        sys.exit("Not enough data for a train/test split.")

    vec = TfidfVectorizer(token_pattern=r"[^\W\d_]{2,}", max_features=50000)
    x_train = vec.fit_transform(train["text"])
    x_test = vec.transform(held["text"])
    print(f"rows={len(df)} train={len(train)} test={len(held)} normalize={a.normalize}")

    models = {
        "LogisticRegression": LogisticRegression(max_iter=1000, random_state=42),
        "NaiveBayes": MultinomialNB(),
        "LinearSVC": LinearSVC(random_state=42),
    }
    for name, model in models.items():
        t = time.perf_counter()
        pred = model.fit(x_train, train["label"]).predict(x_test)
        score = f1_score(held["label"], pred, average="macro")
        print(f"\n=== {name}: macro-F1={score:.4f} time={time.perf_counter() - t:.2f}s")
        print(classification_report(held["label"], pred, digits=3, zero_division=0))
    print(f"TOTAL TIME: {time.perf_counter() - start:.2f}s")


if __name__ == "__main__":
    main()
