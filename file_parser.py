from abc import ABC, abstractmethod
import logging

class BaseParser(ABC):
    @abstractmethod
    def parse(self, filepath: str) -> str:
        """Abstract method to parse file content. """
        pass

class TxtParser(BaseParser):
    def parse(self, filepath: str) -> str:
        try:
            with open(filepath, 'r') as file:
                return file.read()
        except Exception as e:
            logging.error(f"Error reading text file: {e}")
            return "Error reading text file"