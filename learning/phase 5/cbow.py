from gensim.models import Word2Vec

sentences = [
    ["the", "king", "lives", "in", "palace"],
    ["the", "queen", "lives", "in", "palace"],
    ["the", "prince", "lives", "in", "palace"],
    ["doctor", "works", "in", "hospital"],
    ["teacher", "works", "in", "school"],
    ["student", "studies", "in", "school"]
]

model = Word2Vec(
    sentences=sentences,
    vector_size=100,
    window=2,
    min_count=1,
    workers=1,
    sg=0,
    epochs=100
)

print(model.wv["king"])

print(model.wv.most_similar("king", topn=3))