import base64
import requests

api_endpoint = "http://localhost:11434/api/generate"
api_chat_endpoint = "http://localhost:11434/api/chat"

def call_generate_ollama():
    data = {
        "model": "llama3.2:latest",
        "stream": False,
        "prompt": "Act as a translator machine. Translate this to Spanish: car"
    }
    
    response = requests.post(api_endpoint, json = data)

    if response.status_code == 200:
        response_data = response.json()
        print(response_data["response"])
    else:
        print("Failed to get response from Ollama API")

def call_generate_multimodal():
    with open("images/example.jpg") as image_file:
        image_data = image_file.read()
        base64_image_data = base64.b64encode(image_data)
        base64_image_string = base64_image_data.decode('utf-8')

    data = {
        "model": "llava",
        "stream": False,
        "prompt": "Describe the image provided",
        "iamges": [base64_image_string]
    }

    response = requests.post(api_endpoint, json = data)

    if response.status_code == 200:
        response_data = response.json()
        print(response_data["response"])
    else:
        print("Failed to get response from Ollama API")

def call_chat():
    data = {
        'model': 'llama3.2:latest',
        'stream': False,
        'messages': [{
            'role': 'system',
            'content': 'YOU ONLY SPEAK IN UPPERCASE'
        },{
            'role': 'user',
            'content': 'Hello'
        }]
    }

    response = requests.post(api_chat_endpoint, json = data)

    if response.status_code == 200:
        response_data = response.json()
        print(response_data['message'])
    else:
        print("Failed to get response from Ollama API")

def main():
    call_chat()

if __name__ == "__main__":
    main()
