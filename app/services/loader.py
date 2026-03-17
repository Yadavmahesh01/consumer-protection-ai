from langchain_community.document_loaders import PyPDFLoader


def load_documents():

    loader = PyPDFLoader(r"C:\Users\mahesh yadav\Downloads\consumer_protection_dataset_2019.pdf")

    documents = loader.load()

    return documents