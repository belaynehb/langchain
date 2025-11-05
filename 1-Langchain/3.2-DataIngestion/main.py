#
from langchain_community.document_loaders import TextLoader
loader = TextLoader('speech.txt')
text_document =  loader.load()  # Returns list of documents
print(text_document)    