
import torch
import torch.nn as nn

def get_embeddings():

    text = input("Enter your sentence: ")

    # Basic tokenization
    tokens = text.lower().split()

    # Create vocabulary
    vocab = {
        word: index
        for index, word in enumerate(set(tokens))
    }

    # Convert tokens into IDs
    token_ids = [vocab[word] for word in tokens]

    # Convert to tensor
    token_ids = torch.tensor(token_ids)

    # Embedding layer
    embedding = nn.Embedding(
        num_embeddings=len(vocab),
        embedding_dim=4
    )

    # Generate embeddings
    X = embedding(token_ids)

    print("\nTokens:", tokens)
    print("Token IDs:", token_ids)
    print("Embeddings:\n", X)
    print("Shape:", X.shape)

    return X


if __name__ == "__main__":
    X = get_embeddings()
