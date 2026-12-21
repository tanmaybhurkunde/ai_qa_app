
from pathlib import Path
from langchain_community.document_loaders import TextLoader


def load_documents(directory="documents"):
    documents = []
    directory_path = Path(directory)

    for file_path in directory_path.glob("*.txt"):
        if file_path.stat().st_size == 0:
            print(f"Skipping empty file: {file_path.name}")
            continue

        loader = TextLoader(
            str(file_path),
            encoding="utf-8"
        )

        documents.extend(loader.load())

    return documents


if __name__ == "__main__":
    documents = load_documents()

    print(f"Total documents loaded: {len(documents)}")

    for document in documents:
        print("\nSource:", document.metadata["source"])
        print("Characters:", len(document.page_content))




















# from langchain_community.document_loaders import TextLoader


# def load_documents(file_path="documents/sample.txt"):
#     loader = TextLoader(file_path)
#     documents = loader.load()

#     return documents


# if __name__ == "__main__":
#     documents = load_documents()

#     for document in documents:
#         print("Content:")
#         print(document.page_content)

#         print("\nMetadata:")
#         print(document.metadata)
