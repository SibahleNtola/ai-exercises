from abc import ABC, abstractmethod


class DatabaseConnection(ABC):

    def __init__(self, config):
        self.host = config.get("host")
        self.port = config.get("port")
        self.username = config.get("username")
        self.password = config.get("password")
        self.database = config.get("database")
        self.use_ssl = config.get("use_ssl", False)

    @abstractmethod
    def connect(self):
        pass