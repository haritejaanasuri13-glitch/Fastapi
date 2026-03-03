from abc import ABC, abstractmethod

class StorageService(ABC):

    @abstractmethod
    def upload(self, file, path): pass

    @abstractmethod
    def delete(self, path): pass