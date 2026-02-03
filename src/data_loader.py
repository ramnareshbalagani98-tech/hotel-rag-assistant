import json
from typing import List, Dict


class HotelDatabase:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.hotels = self._load_db()

    def _load_db(self) -> List[Dict]:
        with open(self.db_path, "r") as f:
            return json.load(f)

    def get_all_hotels(self) -> List[Dict]:
        return self.hotels
