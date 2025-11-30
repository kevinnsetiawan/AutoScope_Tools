# Lokasi: modules/base_module.py
from abc import ABC, abstractmethod

class BaseModule(ABC):
    def __init__(self, target):
        self.target = target
        self.results = []

    @abstractmethod
    def run(self):
        """Setiap modul wajib memiliki fungsi ini"""
        pass

    def get_results(self):
        return self.results