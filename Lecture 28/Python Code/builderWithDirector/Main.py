from HttpRequest import HttpRequest
from HttpRequestDirector import HttpRequestDirector


# Main Execution
def main():
    # Normal Request from Builder Directly
    normal_request = (
        HttpRequest.HttpRequestBuilder()
        .with_url("https://api.example.com")
        .with_method("POST")
        .with_header("Content-Type", "application/json")
        .with_header("Accept", "application/json")
        .with_query_params("key", "12345")
        .with_body('{"name": "Aditya"}')
        .with_timeout(60)
        .build()
    )

    normal_request.execute()  # Guaranteed to be in a consistent state

    print("\n----------------------------\n")

    get_request = HttpRequestDirector.create_get_request("https://api.example.com/users")
    get_request.execute()

    print("\n----------------------------\n")

    post_request = HttpRequestDirector.create_json_post_request(
        "https://api.example.com/users",
        '{"name": "Aditya", "email": "aditya@example.com"}',
    )
    post_request.execute()


if __name__ == "__main__":
    main()
