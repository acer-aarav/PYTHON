from openai import OpenAI

client = OpenAI()

try:
    result = client.models.list()
    print("OpenAI API Connected!")

except Exception as e:
    print("Error:", e)
