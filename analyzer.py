from transformers import pipeline
import warnings

warnings.filterwarnings("ignore")

# Zero-shot classification pipeline
classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"
)

CATEGORIES = [
    "Artificial Intelligence",
    "Finance",
    "Disaster",
    "Politics",
    "Sports",
    "Entertainment",
    "Technology",
    "Health",
    "Business"
]


def classify_headline(text):
    if len(text.strip()) < 3:
        return "Unknown"

    result = classifier(text, CATEGORIES)
    return result["labels"][0]
