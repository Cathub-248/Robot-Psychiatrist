import requests

HOST = "http://localhost:11434"
# POST_TEST = "https://posttestserver.dev/p/kqsqq7hexihnesny/post"

user_input = ""
while user_input.strip() != "bye" and user_input.strip() != "goodbye":    
    user_input = input("Ask me a question: ")
    response = requests.post(f"{HOST}/api/chat", json={
        "model": "SillyBot",
        "messages": [
            {
                "role": "user",
                "content": f"{user_input}"
                
            }
        ],
        "stream": False,
    }, timeout=300)
    response.raise_for_status()
    print(response.json()["message"]["content"])