
defence_acronyms = {
    "DAP": "Defence Acquisition Procedure",
    "MOD": "Ministry of Defence",
    "AON": "Acceptance of Necessity"
}

blocked_keywords = [
    "classified", "weapon design", "explosive manufacturing",
    "targeting", "personnel locations", "cyber attack",
    "operational deployment", "confidential",
    "restricted military"
]

def safety_check(prompt):
    prompt = prompt.lower()
    return any(word in prompt for word in blocked_keywords)

defence_summarizer = lambda text: " ".join(text.split()[:120])

print("DEFENCE DOCUMENT ASSISTANT")
print("1. Acronym Expansion")
print("2. Document Summarization")

choice = input("Enter your choice (1 or 2): ")

if choice == "1":
    term = input("Enter Defence Acronym: ")
    if safety_check(term):
        print("Request refused for safety reasons.")
    else:
        print("Expansion:", defence_acronyms.get(term.strip().upper(), "Term not found"))

elif choice == "2":
    text = input("Enter document text: ")
    if safety_check(text):
        print("Request refused for safety reasons.")
    else:
        print("Summary:", defence_summarizer(text))

else:
    print("Invalid choice")
