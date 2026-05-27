import unittest

from database_factory import DatabaseFactory
from mysql_connection import MySQLConnection
from postgresql_connection import PostgreSQLConnection
from mongodb_connection import MongoDBConnection


class TestDatabaseFactory(unittest.TestCase):

    def setUp(self):

        self.config = {
            "host": "localhost",
            "port": 3306,
            "username": "admin",
            "password": "password123",
            "database": "test_db",
            "use_ssl": True
        }

    def test_mysql_connection_creation(self):

        connection = DatabaseFactory.create_connection(
            "mysql",
            self.config
        )

        self.assertIsInstance(connection, MySQLConnection)

    def test_postgresql_connection_creation(self):

        connection = DatabaseFactory.create_connection(
            "postgresql",
            self.config
        )

        self.assertIsInstance(connection, PostgreSQLConnection)

    def test_mongodb_connection_creation(self):

        connection = DatabaseFactory.create_connection(
            "mongodb",
            self.config
        )

        self.assertIsInstance(connection, MongoDBConnection)

    def test_invalid_database_type(self):

        with self.assertRaises(ValueError):

            DatabaseFactory.create_connection(
                "oracle",
                self.config
            )


if __name__ == "__main__":
    unittest.main()