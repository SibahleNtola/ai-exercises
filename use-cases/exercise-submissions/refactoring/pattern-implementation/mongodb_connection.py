from database_connection import DatabaseConnection


class MongoDBConnection(DatabaseConnection):

    def __init__(self, config):
        super().__init__(config)

        self.pool_size = config.get("pool_size", 5)
        self.retry_attempts = config.get("retry_attempts", 3)

    def connect(self):

        connection_string = (
            f"mongodb://{self.username}:{self.password}"
            f"@{self.host}:{self.port}/{self.database}"
            f"?retryAttempts={self.retry_attempts}"
            f"&poolSize={self.pool_size}"
        )

        if self.use_ssl:
            connection_string += "&ssl=true"

        print("Connecting to MongoDB database...")
        print(connection_string)

        return connection_string