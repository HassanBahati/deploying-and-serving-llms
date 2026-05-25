from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key='testing-key')

'''
We can deploy models eg
vllm serve Qwen/Qwen2.5-1.5B-Instruct --gpu_memory_utilization 0.7
which then hosts the model on the local machine.

We can thereafter use a client like openai to generate text using the hosted model.
'''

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