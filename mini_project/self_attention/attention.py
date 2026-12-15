
import torch
import math

def self_attention(X):

    d_model = X.shape[-1]

    # 1. Initialize weight matrices
    Wq = torch.randn(d_model, d_model)
    Wk = torch.randn(d_model, d_model)
    Wv = torch.randn(d_model, d_model)

    # 2. Generate Query, Key and Value
    Q = X @ Wq
    K = X @ Wk
    V = X @ Wv

    print("\nQuery (Q):\n", Q)
    print("\nKey (K):\n", K)
    print("\nValue (V):\n", V)

    # 3. Calculate attention scores
    scores = Q @ K.T

    print("\nAttention Scores:\n", scores)

    # 4. Scale scores
    scaled_scores = scores / math.sqrt(d_model)

    # 5. Apply Softmax
    attention_weights = torch.softmax(
        scaled_scores,
        dim=-1
    )

    print("\nAttention Weights:\n", attention_weights)

    # 6. Calculate final output
    output = attention_weights @ V

    print("\nFinal Attention Output:\n", output)

    return output
