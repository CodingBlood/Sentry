import ollama
from weatherapi import weather_api

AVAILABLE_TOOLS = {"weather_api": weather_api}
def call_model(msg: list) -> ollama.ChatResponse:
    res = ollama.chat(
        model='cogito:8b',
        messages=msg,
        tools=[weather_api])
    return res

# messages = [
#     {'role': 'system', 'content': 'You are a cheerful weather assistant. Answer in a fun way. For any question that depends on current weather, always call the weather_api tool. Never guess weather.'},
#     {'role': 'user', 'content': 'Should I bike to campus in Delft right now?'},
# ]
#
# response = call_model(messages)
# messages.append(response.message)
# tool_calls = response.message.tool_calls
# print(tool_calls)
# if tool_calls is not None:
#     function_name = tool_calls[0].function.name
#     arguments = tool_calls[0].function.arguments
#     if function_name in AVAILABLE_TOOLS:
#         tool_function = AVAILABLE_TOOLS[function_name]
#         tool_result = tool_function(**arguments)
#     else:
#         tool_result = f"Error: no tool named {function_name}. Available tools: {list(AVAILABLE_TOOLS)}"
#     print(tool_result)
#     messages.append({'role': 'tool', 'content': tool_result, 'tool_name': function_name})
#     reply = call_model(messages)
#     print(reply.message.content)
#
# else:
#     print(response.message.content)

# print(weather_api('delft'))


# questions = ["What's the weather in Delft?", "Should I bike to campus in Delft?", "Do I need an umbrella in Pune?", "Is it cold in Amsterdam?"]
#
# for question in questions:
#     count = 0
#     for i in range(1):
#         messages = [
#             {'role': 'system',
#              'content': 'You are a cheerful weather assistant. For any question that depends on weather, always call the weather_api tool. Never guess weather.'},
#             {'role': 'user', 'content': ''},
#         ]
#         messages[1]['content'] = question
#         response = call_model(messages)
#         tool_calls = response.message.tool_calls
#         messages.append(response.message)
#         if tool_calls is not None:
#             function_name = tool_calls[0].function.name
#             arguments = tool_calls[0].function.arguments
#             if function_name in AVAILABLE_TOOLS:
#                 tool_function = AVAILABLE_TOOLS[function_name]
#                 tool_result = tool_function(**arguments)
#                 count += 1
#             else:
#                 tool_result = f"Error: no tool named {function_name}. Available tools: {list(AVAILABLE_TOOLS)}"
#             messages.append({'role': 'tool', 'content': tool_result, 'tool_name': function_name})
#             messages[0] = {'role': 'system', 'content': 'You are a cheerful weather assistant. Answer in a fun way, using only facts from the tool result.'}
#             reply = call_model(messages)
#             print(reply.message.content)
#         else:
#             print(response.message.content)
#     print(question ," : " , count , "/1")

MAX_STEPS = 30
questions = ["What's the weather in Delft, Pune, Jabalpur, Chennai, Xyzzyville, Munich and Delhi?"]
messages = [
        {'role': 'system',
         'content': "You are a weather assistant. For any question that depends on the weather, call the weather_api tool once for each city. Never guess the weather. If a tool returns an error, tell the user what went wrong for that city. When you have results for every city, give a short final answer."},
        {'role': 'user', 'content': questions[0]},
    ]
for step in range(MAX_STEPS):
    response = call_model(messages)
    tool_calls = response.message.tool_calls
    messages.append(response.message)
    if tool_calls is not None:
        for tool_call in tool_calls:
            function_name = tool_call.function.name
            arguments = tool_call.function.arguments
            if function_name in AVAILABLE_TOOLS:
                tool_function = AVAILABLE_TOOLS[function_name]
                try:
                    tool_result = tool_function(**arguments)
                except Exception as error:
                    tool_result = f"tool call failed -> Error: {error}"
            else:
                tool_result = f"Error: no tool named {function_name}. Available tools: {list(AVAILABLE_TOOLS)}"
            print(tool_result)
            messages.append({'role': 'tool', 'content': tool_result, 'tool_name': function_name})
    else:
        print(response.message.content)
        break
else:
    print("Max Steps Reached")

