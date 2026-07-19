from io import StringIO

import pandas as pd

TEXT_COLUMN_ALIASES = (
    "text",
    "review",
    "review_text",
    "tweet_text",
    "tweettext",
    "reply_text",
    "replytext",
    "full_text",
    "content",
    "comment",
    "message",
)


def get_texts_from_dataframe(df, limit=None):
    normalized_columns = {str(column).strip().lower(): column for column in df.columns}
    text_column = next(
        (normalized_columns[alias] for alias in TEXT_COLUMN_ALIASES if alias in normalized_columns),
        None,
    )
    if text_column is None:
        aliases = ", ".join(TEXT_COLUMN_ALIASES)
        return None, f"CSV must include one text column: {aliases}"

    texts = [
        text
        for text in df[text_column].dropna().astype(str).str.strip().tolist()
        if text
    ]
    if limit is not None:
        texts = texts[:limit]
    if not texts:
        return None, f"Column '{text_column}' has no usable text rows."

    return texts, None


def load_csv(file):
    try:
        df = pd.read_csv(file)
        return get_texts_from_dataframe(df)
    except Exception as e:
        return None, str(e)


def load_csv_bytes(content, limit=None):
    try:
        text = content.decode("utf-8-sig")
        df = pd.read_csv(StringIO(text))
        return get_texts_from_dataframe(df, limit=limit)
    except UnicodeDecodeError:
        return None, "CSV must use UTF-8 encoding."
    except pd.errors.EmptyDataError:
        return None, "CSV file is empty."
    except pd.errors.ParserError:
        return None, "CSV could not be parsed."


def results_to_dataframe(results):
    df = pd.DataFrame(results)
    df = df[["text", "label", "polarity", "subjectivity", "emoji"]]
    return df


def get_summary(results):
    total = len(results)
    positive = sum(1 for r in results if r["label"] == "Positive")
    negative = sum(1 for r in results if r["label"] == "Negative")
    neutral = sum(1 for r in results if r["label"] == "Neutral")
    return {
        "Total": total,
        "Positive 😊": positive,
        "Negative 😞": negative,
        "Neutral 😐": neutral
    }
