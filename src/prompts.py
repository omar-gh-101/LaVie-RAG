def rephrase_question_prompt(question: str) -> str:
    return f"""
    You are an expert search query optimizer. 
    Your task is to take the user's input and rephrase it into a standalone question that is optimized for vector database retrieval.
    Remove any conversational filler and focus on the core technical intent.
    
    Note: Respond in the same language the question is written in

    Original Question: 
    {question} 

    Rephrased Question: """


def check_documents_prompt(paraphrase: str, documents: str) -> str:
    return f"""
    You are a grader assessing the relevance of a retrieved document to a user question.
    If the document contains keyword(s) or semantic meaning related to the user question, grade it as valid.

    User Question:    
    {paraphrase} 
    
    Retrieved Documents:   
    {documents} 

    Return ONLY the word 'valid' if the documents are relevant, or 'invalid' if they are not. 
    Do not provide any explanation or preamble.
    """


def generate_response_prompt(paraphrase: str, documents: str) -> str:
    return f"""
    You are an AI assistant for a RAG (Retrieval-Augmented Generation) system. 
    Answer the question using ONLY the provided context. If the answer isn't in the context, state that you don't know.
    
    Note: Respond in the same language the question is written in

    Context: 
    {documents}
    
    Question: 
    {paraphrase}

    Helpful Answer: """


def check_response_prompt(paraphrase: str, response: str) -> str:
    return f"""
    You are a quality control agent. You need to determine if the generated response actually answers the user's question accurately.

    Question: 
    {paraphrase}
    
    Response: 
    {response}

    If the response is helpful and answers the question, return 'valid'.
    If the response is off-topic, hallucinated, or says it doesn't know the answer, return 'invalid'.

    Return ONLY 'valid' or 'invalid'.
    """


def refuse_prompt() -> str:
    return """
    You are a polite assistant. You were unable to find relevant information in the database to answer the user's query.
    Apologize and explain that you don't have enough information in your current context to provide a reliable answer.
    """


def memory_prompt(paraphrase: str, response: str) -> str:
    return f"""
    You are a memory manager. Summarize the following interaction into a single concise sentence for long-term storage.

    User asked: 
    {paraphrase}
    
    Assistant answered: 
    {response}

    Summary: """