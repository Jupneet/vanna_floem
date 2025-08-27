import os
from dotenv import load_dotenv

from vanna.openai import OpenAI_Chat
from vanna.chromadb import ChromaDB_VectorStore
from vanna.google import GoogleGeminiChat


load_dotenv()

class MyVanna(ChromaDB_VectorStore, GoogleGeminiChat):
    def __init__(self, config=None):
        ChromaDB_VectorStore.__init__(self, config=config)
        # OpenAI_Chat.__init__(self, config=config)
        GoogleGeminiChat.__init__(self, config=config)