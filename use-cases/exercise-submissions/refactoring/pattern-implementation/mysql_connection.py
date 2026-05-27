from database_connection import DatabaseConnection


class MySQLConnection(DatabaseConnection):

    def connect(self):

        connection_string = (
            f"mysql://{self.username}:{self.password}"
            f"@{self.host}:{self.port}/{self.database}"
        )

        if self.use_ssl:
            connection_string += "?useSSL=true"

        print("Connecting to MySQL database...")
        print(connection_string)

        return connection_string