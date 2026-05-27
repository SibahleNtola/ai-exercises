from mysql_connection import MySQLConnection
from postgresql_connection import PostgreSQLConnection
from mongodb_connection import MongoDBConnection


class DatabaseFactory:

    @staticmethod
    def create_connection(db_type, config):

        if db_type == "mysql":
            return MySQLConnection(config)

        elif db_type == "postgresql":
            return PostgreSQLConnection(config)

        elif db_type == "mongodb":
            return MongoDBConnection(config)

        else:
            raise ValueError(f"Unsupported database type: {db_type}")