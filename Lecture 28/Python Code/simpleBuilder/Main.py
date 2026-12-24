from HttpRequest import HttpRequest


# Main Execution
def main():
    # Using Builder Pattern (nested class)
    request = (
        HttpRequest.HttpRequestBuilder()
        .with_url("https://api.example2.com")
        .with_method("POST")
        .with_header("Content-Type", "application/json")
        .with_header("Accept", "application/json")
        .with_query_params("key", "12345")
        .with_body('{"name": "Aditya"}')
        .with_timeout(60)
        .build()
    )

    request.execute()  # Guaranteed to be in a consistent state


if __name__ == "__main__":
    main()
