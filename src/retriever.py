from typing import List, Dict


class HotelRetriever:
    def __init__(self, hotels: List[Dict]):
        self.hotels = hotels

    def search(self, user_query: str) -> List[Dict]:
        query = user_query.lower()
        results = []

        for hotel in self.hotels:
            score = 0

            for value in hotel.values():
                if isinstance(value, str) and value.lower() in query:
                    score += 1

            if score > 0:
                results.append((score, hotel))

        results.sort(reverse=True, key=lambda x: x[0])
        return [hotel for _, hotel in results[:3]]
