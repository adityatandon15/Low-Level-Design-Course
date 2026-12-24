from abc import ABC, abstractmethod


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

    # Nested Step interfaces
    class UrlStep(ABC):

        @abstractmethod
        def with_url(self, url: str) -> "HttpRequest.MethodStep":
            pass

    class MethodStep(ABC):

        @abstractmethod
        def with_method(self, method: str) -> "HttpRequest.HeaderStep":
            pass

    class HeaderStep(ABC):

        @abstractmethod
        def with_header(self, key: str, value: str) -> "HttpRequest.OptionalStep":
            pass

    class OptionalStep(ABC):

        @abstractmethod
        def with_body(self, body: str) -> "HttpRequest.OptionalStep":
            pass

        @abstractmethod
        def with_timeout(self, timeout: int) -> "HttpRequest.OptionalStep":
            pass

        @abstractmethod
        def build(self) -> "HttpRequest":
            pass

    # Concrete step builder as nested class.
    # The order of the steps comes from the return types, so in Python it is
    # enforced by type checkers and IDE autocomplete, not at runtime.
    class HttpRequestStepBuilder(UrlStep, MethodStep, HeaderStep, OptionalStep):

        # Treated as private: always start with get_builder().
        def __init__(self):
            self.__req = HttpRequest()

        # UrlStep implementation
        def with_url(self, url: str) -> "HttpRequest.MethodStep":
            self.__req._url = url
            return self

        # MethodStep implementation
        def with_method(self, method: str) -> "HttpRequest.HeaderStep":
            self.__req._method = method
            return self

        # HeaderStep implementation
        def with_header(self, key: str, value: str) -> "HttpRequest.OptionalStep":
            self.__req._headers[key] = value
            return self

        # OptionalStep implementation
        def with_body(self, body: str) -> "HttpRequest.OptionalStep":
            self.__req._body = body
            return self

        def with_timeout(self, timeout: int) -> "HttpRequest.OptionalStep":
            self.__req._timeout = timeout
            return self

        def build(self) -> "HttpRequest":
            if not self.__req._url:
                raise RuntimeError("URL cannot be empty")
            return self.__req

        # Static method to start the building process
        @staticmethod
        def get_builder() -> "HttpRequest.UrlStep":
            return HttpRequest.HttpRequestStepBuilder()
