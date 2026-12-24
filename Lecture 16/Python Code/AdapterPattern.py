from abc import ABC, abstractmethod


# 1. Target interface expected by the client
class IReports(ABC):

    # now takes the raw data string and returns JSON
    @abstractmethod
    def get_json_data(self, data: str) -> str:
        pass


# 2. Adaptee: provides XML data from a raw input
class XmlDataProvider:

    # Expect data in "name:id" format (e.g. "Alice:42")
    def get_xml_data(self, data: str) -> str:
        sep = data.index(":")
        name = data[:sep]
        id = data[sep + 1:]
        # Build an XML representation
        return f"<user><name>{name}</name><id>{id}</id></user>"


# 3. Adapter: implements IReports by converting XML → JSON
class XmlDataProviderAdapter(IReports):

    def __init__(self, provider: XmlDataProvider):
        self.__xml_provider = provider

    def get_json_data(self, data: str) -> str:
        # 1. Get XML from the adaptee
        xml = self.__xml_provider.get_xml_data(data)

        # 2. Naïvely parse out <name> and <id> values
        start_name = xml.index("<name>") + 6
        end_name = xml.index("</name>")
        name = xml[start_name:end_name]

        start_id = xml.index("<id>") + 4
        end_id = xml.index("</id>")
        id = xml[start_id:end_id]

        # 3. Build and return JSON
        return f'{{"name":"{name}", "id":{id}}}'


# 4. Client code works only with IReports
class Client:

    def get_report(self, report: IReports, raw_data: str) -> None:
        print(f"Processed JSON: {report.get_json_data(raw_data)}")


# Main Execution
def main():
    # 1. Create the adaptee
    xml_prov = XmlDataProvider()

    # 2. Make our adapter
    adapter: IReports = XmlDataProviderAdapter(xml_prov)

    # 3. Give it some raw data
    raw_data = "Alice:42"

    # 4. Client prints the JSON
    client = Client()

    client.get_report(adapter, raw_data)
    # → Processed JSON: {"name":"Alice", "id":42}


if __name__ == "__main__":
    main()
