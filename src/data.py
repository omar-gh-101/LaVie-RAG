# --- Imports --- #
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

from model import embeddings

import sys
import time

def store_file_contents(filepath: str, database: Chroma, batch_size: int, pause_duration: int) -> None:
    """
    Reads the text file given and splits the data into batches using a text splitter.
    Then stores all the contents of each batch in the vector database, To respect the rate limits of
    the embeddings model a pause duration is set between each batch

    :param filepath: The path to the file to be read
    :param database: The Chroma database
    :param batch_size: The size of each batch to be processed
    :param pause_duration: the duration between each store in seconds
    """

    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()

        # --- Split Text --- #
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        splits = text_splitter.split_text(content)

        # --- Notify The User --- #
        print("Starting The Storing Process")
        print("-----------------------------------------------")

        # ---- Storing Loop ---- #
        for i in range(0, len(splits), batch_size):

            # --- Define The Current Batch To Be Saved --- #
            batch = splits[i: i + batch_size]

            # --- Notify The User --- #
            print(f"Uploading batch {i // batch_size + 1} (Chunks {i} to {i + len(batch)})")

            # --- Save The Batch To The DataBase --- #
            database.add_texts(texts=batch)

            # --- Notify The User --- #
            print(f"Batch done. Sleeping for {pause_duration} seconds to respect rate limits...")
            print("-----------------------------------------------")

            # --- Pause To Respect Rate Limit --- #
            if i + batch_size < len(splits):
                time.sleep(pause_duration)
            else:
                print("Finished uploading final batch!")

    except FileNotFoundError:
        sys.exit(f"File Not Found In The Provided Path {filepath}")

# --- Define Vector Store --- #
vectorstore = Chroma(
    collection_name="LaVie",
    embedding_function=embeddings,
    persist_directory="../data/database"
)

# --- Define The Retriever --- #
retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs={"k": 5})

if __name__ == "__main__":
    store_file_contents("../data/Chunk_1", vectorstore, 10, 10)