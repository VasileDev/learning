from sentence_transformers import SentenceTransformer

# Downloading & Loading / Loading a pretrained Sentence Transformer model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Sentences to encode
sentences = [
    "The dog is running outside.",
    "A puppy runs through the garden.",
    "Python is a programming language.",
    "I enjoy writing software in Python."
]

# Calculate embeddings
embeddings = model.encode(sentences)
print(embeddings.shape)

# Calculate the embeddings similarities
similarities = model.similarity(embeddings, embeddings)
print(similarities)