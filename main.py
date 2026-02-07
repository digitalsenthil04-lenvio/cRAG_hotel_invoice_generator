# main.py

from retriever import retrieve
from crag import run_crag
from invoice_generator import generate_invoice


def run_invoice_pipeline(query):
    print("\n🔎 USER QUERY:")
    print(query)

    # Step 1 → Retrieve
    context = retrieve(query)

    print("\n📄 RETRIEVED CONTEXT:")
    print(context)

    # Step 2 → Evaluate
    result = run_crag(context)

    print("\n🧠 cRAG EVALUATION:")
    print("Quality:", result["quality"])
    print("Decision:", result["decision"]["action"])

    # Step 3 → Correction if needed
    if result["decision"]["action"] == "Retrieve_again":
        refined_query = result["decision"]["refined_query"]
        print("\n🔁 RETRYING WITH:", refined_query)

        context = retrieve(refined_query)
        result = run_crag(context)

        print("\n📄 NEW CONTEXT:")
        print(context)

        print("\n🧠 NEW QUALITY:", result["quality"])

        if result["decision"]["action"] == "Retrieve_again":
            print("\n❌ Still insufficient data. Cannot generate invoice.")
            return

    # Step 4 → Generate invoice
    print("\n💰 GENERATING INVOICE...\n")
    invoice = generate_invoice(context)

    print(invoice)


if __name__ == "__main__":
    query = "Generate invoice for booking GP123"
    run_invoice_pipeline(query)
