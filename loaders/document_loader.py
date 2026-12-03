from langchain_community.document_loaders import TextLoader

loader = TextLoader("documents/sample.txt")

documents = loader.load()

for document in documents:
    print("Content:")
    print(document.page_content)

    print("\nMetadata:")
    print(document.metadata)