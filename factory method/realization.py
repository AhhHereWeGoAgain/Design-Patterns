from abc import ABC, abstractmethod

class Parser(ABC):
    @abstractmethod
    def parse(self, file_path: str):
        pass

class JsonParser(Parser):
    def parse(self, file_path: str):
        return "JsonParser parse-method triggered"

class XmlParser(Parser):
    def parse(self, file_path: str):
        return "XmlParser parse-method triggered"


class CsvParser(Parser):
    def parse(self, file_path: str):
        return "CsvParser parse-method triggered"

class ParserFactory:
    def get_parser(self, file_path: str) -> Parser:
        file_format = file_path.split('.')[-1]
        match file_format:
            case 'json':
                return JsonParser()
            case 'xml':
                return XmlParser()
            case 'csv':
                return CsvParser()
            case _:
                raise ValueError(f"Unsupported format: {file_format}")

if __name__ == '__main__':
    file_paths = ["tmp.csv", "tmp.json"]
    parser_factory = ParserFactory()

    for file_path in file_paths:
        parser = parser_factory.get_parser(file_path)
        status = parser.parse(file_path)
        print(status)