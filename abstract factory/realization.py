from abc import ABC, abstractmethod

class DatabaseFactory(ABC):
    @abstractmethod
    def create_connection(self):
        pass

    @abstractmethod
    def create_query_builder(self):
        pass

class PostgresFactory(DatabaseFactory):
    def create_connection(self):
        return PostgresConnection()

    def create_query_builder(self):
        return PostgresQueryBuilder()

class PostgresConnection:

    def __init__(self):
        print("PostgresConnection created")

class PostgresQueryBuilder:

    def __init__(self):
        print("PostgresQueryBuilder created")

class SQLiteFactory(DatabaseFactory):
    def create_connection(self):
        return SQLiteConnection()

    def create_query_builder(self):
        return SQLiteQueryBuilder()

class SQLiteConnection:

    def __init__(self):
        print("SQLiteConnection created")

class SQLiteQueryBuilder:

    def __init__(self):
        print("SQLiteQueryBuilder created")


def setup_database(factory: DatabaseFactory):

    connection = factory.create_connection()
    query_builder = factory.create_query_builder()

if __name__ == '__main__':
    setup_database(PostgresFactory())
    # setup_database(SQLiteFactory())