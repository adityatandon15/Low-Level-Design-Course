from HttpRequest import HttpRequest


# Main Execution
def main():
    step_request = (
        HttpRequest.HttpRequestStepBuilder.get_builder()
        .with_url("https://api.example.com/products")
        .with_method("POST")
        .with_header("Content-Type", "application/json")
        .with_body('{"product": "Laptop", "price": 49999}')
        .with_timeout(45)
        .build()
    )

    step_request.execute()


if __name__ == "__main__":
    main()
