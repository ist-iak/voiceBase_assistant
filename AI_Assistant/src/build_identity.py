import numpy as np

embeddings = np.load("face_embeddings.npy")

# Normalize each embedding
embeddings = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)

# Mean identity
identity = embeddings.mean(axis=0)

# Normalize identity
identity = identity / np.linalg.norm(identity)

np.save("identity.npy", identity)
print("Saved normalized identity.npy")
