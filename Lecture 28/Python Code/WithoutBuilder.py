class HttpRequest:

    # Python allows only one constructor, so the six overloaded constructors of the
    # Java version become one constructor with default arguments:
    #   HttpRequest(url)
    #   HttpRequest(url, method)
    #   HttpRequest(url, method, timeout)
    #   HttpRequest(url, method, timeout, headers)
    #   HttpRequest(url, method, timeout, headers, query_params)
    #   HttpRequest(url, method, timeout, headers, query_params, body)
    # The problem is still there: the parameter list grows with every new field, and
    # positional calls with many arguments are hard to read.
    def __init__(
        self,
        url: str,  # required
        method: str = "GET",  # required
        timeout: int = 30,  # required
        headers: dict[str, str] | None = None,
        query_params: dict[str, str] | None = None,
        body: str | None = None,
    ):
        self.__url = url
        self.__method = method
        self.__timeout = timeout
        self.__headers = headers if headers is not None else {}
        self.__query_params = query_params if query_params is not None else {}
        self.__body = body

    # Setters (leads to mutable object)
    def set_url(self, url: str) -> None:
        self.__url = url

    def set_method(self, method: str) -> None:
        self.__method = method

    def add_header(self, key: str, value: str) -> None:
        self.__headers[key] = value

    def add_query_param(self, key: str, value: str) -> None:
        self.__query_params[key] = value

    def set_body(self, body: str) -> None:
        self.__body = body

    def set_timeout(self, timeout: int) -> None:
        self.__timeout = timeout

    # Method to execute the HTTP request
    def execute(self) -> None:
        print(f"Executing {self.__method} request to {self.__url}")

        if self.__query_params:
            print("Query Parameters:")
            for key, value in self.__query_params.items():
                print(f"  {key}={value}")

        print("Headers:")
        for key, value in self.__headers.items():
            print(f"  {key}: {value}")

        if self.__body:
            print(f"Body: {self.__body}")

        print(f"Timeout: {self.__timeout} seconds")
        print("Request executed successfully!")


# Main Execution
def main():
    # Using constructors (telescoping constructor problem)
    request1 = HttpRequest("https://api.example.com")
    request2 = HttpRequest("https://api.example.com", "POST")
    request3 = HttpRequest("https://api.example.com", "PUT", 60)

    # Using setters (mutable object problem)
    request4 = HttpRequest("https://api.example.com")
    request4.set_method("POST")
    request4.add_header("Content-Type", "application/json")
    request4.add_query_param("key", "12345")
    request4.set_body('{"name": "Aditya"}')
    request4.set_timeout(60)

    # The problem: what if we forgot to set an important field?
    request4.execute()


if __name__ == "__main__":
    main()
