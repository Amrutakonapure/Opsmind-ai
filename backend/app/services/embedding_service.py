
from sentence_transformers import SentenceTransformer
from threading import Lock

MODEL_NAME = "all-MiniLM-L6-v2"

model = None
model_lock = Lock()


def get_model():
    global model

    if model is None:
        with model_lock:
            if model is None:
                model = SentenceTransformer(
                    MODEL_NAME,
                    device="cpu"
                )

    return model


def generate_embedding(text: str) -> list[float]:
    """
    Generate a 384-dimensional embedding for a text.
    """

    if not text or not text.strip():
        raise ValueError("Cannot generate embedding for empty text.")

    embedding = get_model().encode(
        text,
        normalize_embeddings=True
    )

    return embedding.tolist()
