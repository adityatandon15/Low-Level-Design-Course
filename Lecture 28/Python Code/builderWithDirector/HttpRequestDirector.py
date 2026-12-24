from HttpRequest import HttpRequest


class HttpRequestDirector:

    # Creates a GET request
    @staticmethod
    def create_get_request(url: str) -> HttpRequest:
        return (
            HttpRequest.HttpRequestBuilder()
            .with_url(url)
            .with_method("GET")
            .build()
        )

    # Creates a JSON POST request
    @staticmethod
    def create_json_post_request(url: str, json_body: str) -> HttpRequest:
        return (
            HttpRequest.HttpRequestBuilder()
            .with_url(url)
            .with_method("POST")
            .with_header("Content-Type", "application/json")
            .with_header("Accept", "application/json")
            .with_body(json_body)
            .build()
        )
