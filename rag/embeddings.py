
from langchain_community.embeddings.fastembed import FastEmbedEmbeddings

def get_embedding_model():
    embedding_model = FastEmbedEmbeddings(
        model_name="BAAI/bge-small-en-v1.5"
    )

    return embedding_model

if __name__ == "__main__":
    embedding_model = get_embedding_model()

    text = "How to install ProctorIQ Secure Browser?"

    vector = embedding_model.embed_query(text)

    print("Embedding Dimensions: ", len(vector))
    print("Embedding Vector: ", vector[:10])    