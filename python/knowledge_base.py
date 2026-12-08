
import os


class KnowledgeBase:

    def __init__(self, file_path):
        self.file_path = file_path
        self.faq = {}

    def load_faq(self):

        if not os.path.exists(self.file_path):
            raise FileNotFoundError("FAQ file not found!")

        with open(self.file_path, "r", encoding="utf-8") as file:

            for line in file:

                line = line.strip()

                if not line or ":" not in line:
                    continue

                key, value = line.split(":", 1)

                self.faq[key.strip().lower()] = value.strip()

        return self.faq

    def get_answer(self, keyword):

        return self.faq.get(keyword.lower())
