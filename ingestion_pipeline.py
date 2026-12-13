import os
from langchain_community.document_loaders import TextLoader, DirectoryLoader #help in reading files from a directory
from langchain_text_splitters import CharacterTextSplitter #To split the text into chunks
from langchain_openai import OpenAIEmbeddings #To generate embeddings for the text chunks
from langchain_chroma import Chroma #To store the embeddings in a vector database Chroma
from dotenv import load_dotenv #To load environment variables from a .env file

load_dotenv()

def main():
    print("-------------------main func")

if __name__ == "__main__":
    main()