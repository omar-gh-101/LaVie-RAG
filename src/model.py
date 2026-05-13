# --- Imports --- #
from langchain_google_genai import GoogleGenerativeAI
from langchain_google_genai import GoogleGenerativeAIEmbeddings

# --- Define The Large Language Model --- #
model = GoogleGenerativeAI(model="gemini-3.1-flash-lite-preview")

# --- Define The Embeddings Model --- #
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
