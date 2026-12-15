
from input_embeddings import get_embeddings
from attention import self_attention

X = get_embeddings()

output = self_attention(X)

print("\nSelf Attention Completed!")
print("Output Shape:", output.shape)
