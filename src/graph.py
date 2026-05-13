# --- Imports --- #
from langgraph.graph import START, END, StateGraph
from typing import TypedDict

from data import retriever
from model import model
from prompts import rephrase_question_prompt, check_documents_prompt, check_response_prompt, refuse_prompt, memory_prompt, generate_response_prompt

# ------ State ------ #
class State(TypedDict):
    question : str
    paraphrase : str
    documents : str
    response : str
    status: str
    trials : int
    memory: str

# -------------- Node Functions -------------- #
def rephrase_question(state: State) -> dict:
    prompt = rephrase_question_prompt(state["question"])
    invocation = model.invoke(prompt)

    return {"paraphrase": invocation, "trials": 0}

def retrieve_documents(state: State) -> dict:
    documents = retriever.invoke(state["paraphrase"])

    report = "Documents Retrieved Relevant To The Question: \n\n"
    for document in documents:
        report += f"{document}\n\n"

    return {"documents": report}

def check_documents(state: State) -> dict:
    prompt = check_documents_prompt(state["paraphrase"], state["documents"])
    validation = model.invoke(prompt)

    return {"status": validation}

def documents_router(state: State) -> str:
    return "valid" if state["status"] == "valid" else "invalid"

def generate_response(state: State) -> dict:
    prompt = generate_response_prompt(state["paraphrase"], state["documents"])
    invocation = model.invoke(prompt)

    return {"response": invocation}

def check_response(state: State) -> dict:
    prompt = check_response_prompt(state["paraphrase"], state["response"])
    validation = model.invoke(prompt)

    return {"status": validation}

def response_router(state: State) -> str:
    return "valid" if state["status"] == "valid" else "invalid"

def check_trials(state: State) -> dict:
    return {"status": "valid" if state["trials"] < 5 else "invalid", "trials": state["trials"] + 1}

def trials_router(state: State) -> str:
    return "valid" if state["status"] == "valid" else "invalid"

def refuse(state: State) -> dict:
    prompt = refuse_prompt()
    invocation = model.invoke(prompt)

    return {"response": invocation}

def memory(state: State) -> dict:
    prompt = memory_prompt(state["paraphrase"], state["response"])
    invocation = model.invoke(prompt)

    return {"memory": invocation}

# ------- Graph ------- #
graph = StateGraph(State)

# --------------------- Nodes --------------------- #
graph.add_node("rephrase_question", rephrase_question)
graph.add_node("retrieve_documents", retrieve_documents)
graph.add_node("check_documents", check_documents)
graph.add_node("generate_response", generate_response)
graph.add_node("check_response", check_response)
graph.add_node("check_trials", check_trials)
graph.add_node("refuse", refuse)
graph.add_node("memory", memory)

# --------------------- Edges --------------------- #
graph.add_edge(START, "rephrase_question")
graph.add_edge("rephrase_question", "retrieve_documents")
graph.add_edge("retrieve_documents", "check_documents")
graph.add_conditional_edges("check_documents", documents_router, {"valid": "generate_response", "invalid": "refuse"})
graph.add_edge("refuse", "memory")
graph.add_edge("generate_response", "check_response")
graph.add_conditional_edges("check_response", response_router, {"valid": "memory", "invalid": "check_trials"})
graph.add_conditional_edges("check_trials", trials_router, {"valid": "generate_response", "invalid": "refuse"})
graph.add_edge("memory", END)

# ----- Compile ----- #
app = graph.compile()


