from vllm import LLM, SamplingParams

"""
We can use the vllm library to generate text using a pre-trained model.
"""
def main() -> None:
    llm = LLM("Qwen/Qwen2.5-1.5B-Instruct", gpu_memory_utilization=0.7)
    params = SamplingParams(max_tokens=128, temperature=0.7)

    outputs = llm.generate(
        ["What is special about Python (programming language)?"], params
    )

    print(outputs[0].outputs[0].text.strip())

if __name__ == "__main__":
    main()