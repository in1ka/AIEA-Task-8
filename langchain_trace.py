from pyswip import Prolog
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate

# -----------------------
# Simple RAG retriever
# -----------------------
def retrieve_relevant_kb(query, kb_text):
    """
    Very simple RAG:
    Return only KB lines that mention symbols in the query.
    """
    keywords = query.replace("(", " ").replace(")", " ").replace(".", " ").split()
    relevant_lines = []

    for line in kb_text.splitlines():
        for word in keywords:
            if word in line:
                relevant_lines.append(line)
                break

    return "\n".join(relevant_lines)


# -----------------------
# Load Prolog KB
# -----------------------
prolog = Prolog()
prolog.consult("animals.pl")

query = "warm_blooded(dog)"
results = list(prolog.query(query))
prolog_result = "TRUE" if results else "FALSE"

# -----------------------
# Read KB as text
# -----------------------
with open("animals.pl", "r") as f:
    kb_text = f.read()

# -----------------------
# LangChain setup
# -----------------------
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

prompt = PromptTemplate(
    input_variables=["kb", "query", "result"],
    template=(
        "You are explaining logical inference in simple steps.\n\n"
        "Knowledge Base:\n"
        "{kb}\n\n"
        "Query:\n"
        "{query}\n\n"
        "Prolog Result:\n"
        "{result}\n\n"
        "Explain step-by-step how the query is derived from the facts and rules.\n"
        "End with a clear conclusion."
    )
)

chain = prompt | llm

# -----------------------
# DRY-RUN (NO API CALL)
# -----------------------

retrieved_kb = retrieve_relevant_kb(query, kb_text)

prompt_text = prompt.format(
    kb=retrieved_kb,
    query=query,
    result=prolog_result
)

print("Query:", query)
print("Prolog Result:", prolog_result)

print("\n--- Prompt sent to LLM (LangChain) ---\n")
print(prompt_text)

print("\n--- Example Inference Trace (Logic-LM style) ---\n")
print(
    "1. The knowledge base contains the fact mammal(dog).\n"
    "2. The rule warm_blooded(X) :- mammal(X) applies.\n"
    "3. Since dog is a mammal, warm_blooded(dog) is inferred.\n"
    "Conclusion: warm_blooded(dog) is TRUE."
)

