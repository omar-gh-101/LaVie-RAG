# --- Imports --- #
from graph import State, app

# ------------ Testing ------------ #
dummy_state = State(
    question= "هل يوجد كلية يمكننى الالتحاق بها للحصول على درجة دبلوم فى ترميم الاثار؟",
    paraphrase= "",
    documents= "",
    response= "",
    trials= 0,
    memory= "",
    status=""
)

answer_state = app.invoke(dummy_state)

print("---------------- QUESTION ----------------")
print(answer_state["question"])
print("---------------- Paraphrase ----------------")
print(answer_state["paraphrase"])
print("---------------- DOCUMENTS ----------------")
print(answer_state["documents"])
print("---------------- RESPONSE ----------------")
print(answer_state["response"])
print("---------------- TRIALS ----------------")
print(answer_state["trials"])
print("---------------- MEMORY ----------------")
print(answer_state["memory"])
print("---------------- STATUS ----------------")
print(answer_state["status"])