from src.config import DATA_PATH
from src.data_loader import HotelDatabase
from src.retriever import HotelRetriever
from src.llm_agent import HotelLLMAgent


def run_agent():
    db = HotelDatabase(DATA_PATH)
    hotels = db.get_all_hotels()

    retriever = HotelRetriever(hotels)
    agent = HotelLLMAgent()

    print("\n🏨 Hotel Assistant Ready!\n")

    while True:
        query = input("User: ")
        if query.lower() == "exit":
            break

        matches = retriever.search(query)
        response = agent.generate_response(query, matches)

        print("\nAssistant:", response, "\n")


if __name__ == "__main__":
    run_agent()
