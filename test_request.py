"""Simple script for invoking the workflow endpoint."""
import requests


def main() -> None:
    data = {
        "question": "What happened with OpenAI today?",
        "email": "tucorreo@gmail.com",
    }
    response = requests.post("http://localhost:8000/workflow", json=data, timeout=30)
    print(response.status_code)
    print(response.json())


if __name__ == "__main__":
    main()
