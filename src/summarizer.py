from transformers import pipeline
from src.utils.file_utils import property_file_reader

config = property_file_reader()
SUMMARIZATION_MODEL = config["ModelProperties"]["SUMMARIZATION_MODEL"]

summarizer = pipeline(
    "summarization",
    model=SUMMARIZATION_MODEL
)


def summarize_paper(text: str) -> str:
    summary = summarizer(
        text,
        max_length=150,
        min_length=50,
        do_sample=False
    )
    return summary[0]["summary_text"]
