
defence_acronyms = {
    "DAP": "Defence Acquisition Procedure",
    "MOD": "Ministry of Defence",
    "AON": "Acceptance of Necessity"
}

def defence_assistant(term):
    term = term.strip().upper()
    return defence_acronyms.get(term, "Term not found in dataset")

def defence_summarizer(text):
    sentences = text.split(".")
    summary = ". ".join(s.strip() for s in sentences if s.strip())
    return " ".join(summary.split()[:120])

print("DEFENCE DOCUMENT ASSISTANT")
print("1. Acronym Expansion")
print("2. Document Summarization")

choice = input("Enter your choice (1 or 2): ")

if choice == "1":
    term = input("Enter Defence Acronym: ")
    print("Expansion:", defence_assistant(term))

elif choice == "2":
    text = input("Enter document text: ")
    print("Summary:", defence_summarizer(text))

else:
    print("Invalid choice")
