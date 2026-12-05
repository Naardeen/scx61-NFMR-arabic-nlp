"""Download SANAD (AlKhaleej subset, Hugging Face mirror) and cut a small real sample."""
from datasets import load_dataset

df = load_dataset("Mouwiya/SANAD", split="train").to_pandas()[["text", "label"]]
df.to_csv("data/sanad.csv", index=False)
sample = df.groupby("label").sample(n=100, random_state=42)
sample.to_csv("data/sample/sample.csv", index=False)
print(len(df), "rows ->", "data/sanad.csv;", len(sample), "->", "data/sample/sample.csv")
print(df["label"].value_counts())
