
from langchain_community.document_loaders import TextLoader


def load_documents(file_path="documents/sample.txt"):
    loader = TextLoader(file_path)
    documents = loader.load()

    return documents


if __name__ == "__main__":
    documents = load_documents()

    for document in documents:
        print("Content:")
        print(document.page_content)

        print("\nMetadata:")
        print(document.metadata)
