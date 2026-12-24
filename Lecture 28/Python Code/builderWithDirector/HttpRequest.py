class HttpRequest:

    # Treated as private: requests should only be created through the Builder.
    # Fields use a single underscore so that the nested Builder can set them
    # (names starting with __ would be mangled differently inside the nested class).
    def __init__(self):
        self._url: str | None = None
        self._method: str | None = None
        self._headers: dict[str, str] = {}
        self._query_params: dict[str, str] = {}
        self._body = ""
        self._timeout = 0  # in seconds

    # Method to execute the HTTP request
    def execute(self) -> None:
        print(f"Executing {self._method} request to {self._url}")

        if self._query_params:
            print("Query Parameters:")
            for key, value in self._query_params.items():
                print(f"  {key}={value}")

        print("Headers:")
        for key, value in self._headers.items():
            print(f"  {key}: {value}")

        if self._body:
            print(f"Body: {self._body}")

        print(f"Timeout: {self._timeout} seconds")
        print("Request executed successfully!")

    # Builder class as a nested class
    class HttpRequestBuilder:

        def __init__(self):
            self.__req = HttpRequest()

        # Method chaining
        def with_url(self, u: str) -> "HttpRequest.HttpRequestBuilder":
            self.__req._url = u
            return self

        def with_method(self, method: str) -> "HttpRequest.HttpRequestBuilder":
            self.__req._method = method
            return self

        def with_header(self, key: str, value: str) -> "HttpRequest.HttpRequestBuilder":
            self.__req._headers[key] = value
            return self

        def with_query_params(self, key: str, value: str) -> "HttpRequest.HttpRequestBuilder":
            self.__req._query_params[key] = value
            return self

        def with_body(self, body: str) -> "HttpRequest.HttpRequestBuilder":
            self.__req._body = body
            return self

        def with_timeout(self, timeout: int) -> "HttpRequest.HttpRequestBuilder":
            self.__req._timeout = timeout
            return self

        # Build method to create the immutable HttpRequest object
        def build(self) -> "HttpRequest":
            # Validation logic can be added here
            if not self.__req._url:
                raise RuntimeError("URL cannot be empty")
            return self.__req
