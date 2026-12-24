from retrieve import retrieve_documents


print("Starting retrieval...")

questions = [
    "What are urban heat islands?",
    "What causes urban heat islands?",
    "How can cities reduce urban heat islands?"
]

for question in questions:
    print("\nQuestion:", question)

    result = retrieve_documents(question)

    print("Retrieved documents:", result)