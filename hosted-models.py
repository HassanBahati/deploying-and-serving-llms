from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key='testing-key')

def main() -> None:
    response = client.chat.completions.create(
        model = 'Qwen/Qwen2.5-1.5B-Instruct',
        messages = [
            {'role': 'system', 'content': 'You are a helpful assistant.'},
            {'role': 'user', 'content': 'Summarize the idea of Docker in simple words.'}
        ]
    )

    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()