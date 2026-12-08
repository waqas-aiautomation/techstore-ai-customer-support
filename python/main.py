
from knowledge_base import KnowledgeBase
from config import FAQ_FILE, APP_NAME


def main():

    print("=" * 45)
    print(APP_NAME)
    print("=" * 45)

    try:
        knowledge = KnowledgeBase(FAQ_FILE)

        faq = knowledge.load_faq()

        print(f"Knowledge base loaded: {len(faq)} entries")

        while True:

            question = input("\nAsk a question (or type exit): ").strip().lower()

            if question == "exit":
                print("Thank you for contacting TechStore!")
                break

            answer = knowledge.get_answer(question)

            if answer:
                print("\nSupport:", answer)
            else:
                print("\nSupport: I couldn't find that information.")

    except FileNotFoundError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
