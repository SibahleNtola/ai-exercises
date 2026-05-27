from database_connection import DatabaseConnection


class PostgreSQLConnection(DatabaseConnection):

    def connect(self):

        connection_string = (
            f"postgresql://{self.username}:{self.password}"
            f"@{self.host}:{self.port}/{self.database}"
        )

        if self.use_ssl:
            connection_string += "?sslmode=require"

        print("Connecting to PostgreSQL database...")
        print(connection_string)

        return connection_string