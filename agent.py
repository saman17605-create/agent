from openai import OpenAI

client = OpenAI(api_key="your_api_key_here")

while True:
    user_input = input("You:")

    if user_input.lower() == "exit":
        break


    print("Bot:", response.choices[0].message.content)