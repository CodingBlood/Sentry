import ollama
from weatherapi import weather_api

AVAILABLE_TOOLS = {"weather_api": weather_api}

def call_model(messages: list):
    response = ollama.chat(
        model='cogito:8b',
        messages=messages,
        tools=[weather_api])
    return response

response = call_model([{
            'role':'user',
            'content':'Whats the weather in delft city right now?'
        }])
tool_call = response.message.tool_calls
if tool_call is not None:
    function_name = tool_call[0].function.name
    arguments = tool_call[0].function.arguments
    if function_name in AVAILABLE_TOOLS:
        tool_function = AVAILABLE_TOOLS[function_name]
        tool_result = tool_function(**arguments)
    else:
        tool_result = f"Error: no tool named {function_name}. Available tools: {list(AVAILABLE_TOOLS)}"
    reply = call_model([{
        'role':'user',
        'content':f"The {function_name} tool has been called: {tool_result}. send the user response of tool in a fun manner"
    }])
    print(reply.message.content)

else:
    print(response.message.content)

# print(weather_api('delft'))