# Downloading and loading the embeddings model
from sentence_transformers import SentenceTransformer
import torch

# Check PyTorch device
print("Available device:", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU") 

model = SentenceTransformer("all-MiniLM-L6-v2", device="cuda" if torch.cuda.is_available() else "cpu")