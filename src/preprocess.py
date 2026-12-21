
import pandas as pd
import re

# Load dataset
df = pd.read_csv("data/emails.csv")

# Handle missing values
df["Subject"] = df["Subject"].fillna("")
df["Message"] = df["Message"].fillna("")

# Combine subject and message
df["Email_Text"] = df["Subject"] + " " + df["Message"]

# Clean email text
def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"[^a-zA-Z\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["Cleaned_Text"] = df["Email_Text"].apply(clean_text)

# Convert labels
df["Label"] = df["Spam/Ham"].map({
    "ham": 0,
    "spam": 1
})

# Keep required columns
processed_df = df[["Cleaned_Text", "Label"]]

# Save processed dataset
processed_df.to_csv("data/processed_emails.csv", index=False)

print("Preprocessing completed successfully!")
print("Processed dataset shape:", processed_df.shape)
print("\nLabel distribution:")
print(processed_df["Label"].value_counts())
print("\nMissing values:")
print(processed_df.isnull().sum())
