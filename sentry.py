# import ollama
#
# response = ollama.chat(
#     model='qwen2.5-coder:7b',
#     messages=[{
#         'role':'user',
#         'content':'Say Hi in 1 word'
#     }])
# print(response.message.content)

from weatherapi import weather_api
print(weather_api('delft'))