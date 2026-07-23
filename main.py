import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse


load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError('there is not Apy key!')

# ////// 

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

# /////

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)
messages = [
    {"role": "user", "content": args.user_prompt},
]
model_chat =client.chat.completions.create(
    model='openrouter/free',
    messages=messages
    )

model_response = model_chat.choices[0].message.content

if  model_chat.usage is None:
    raise RuntimeError('Failed API request: no response')

promp_tokens_used = model_chat.usage.prompt_tokens
completion_tokens_used = model_chat.usage.completion_tokens

def main():
    
    if args.verbose is True:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {promp_tokens_used}")
        print(f"Response tokens: {completion_tokens_used}")

    print(model_response)




if __name__ == "__main__":
    main()
