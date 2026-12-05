from config import chat_model,rule
from weather import get_rainfall
from langchain.messages import HumanMessage, SystemMessage
from langgraph.prebuilt import ToolNode
from langgraph.runtime import CONF,CONFIG_KEY_RUNTIME, DEFAULT_RUNTIME

rule("WHAT THE HECK DOES @tool DO?")

print (get_rainfall.name)
print (get_rainfall.description)
print (get_rainfall.args_schema)

rule("LET'S SHOW THE MODEL THE TOOL")

model=chat_model(reasoning_effort="none")

model_with_tools=model.bind_tools([get_rainfall])

messages=[
    SystemMessage("You are an advisor for Sri Lankan paddy farmers."),
    HumanMessage("How much rain has Polonnaruwa had this week?")    
]

reply = model_with_tools.invoke(messages)
messages.append(reply)

print(type(reply))
print(f"Reply: {reply.text}")
for tc in reply.tool_calls:
    print("  ",tc)

rule("LET'S EXECUTE THE TOOL CALLS THAT MODEL MADE")

tool_node= ToolNode([get_rainfall])

NO_GRAPH= {CONF: {CONFIG_KEY_RUNTIME:DEFAULT_RUNTIME}}
observations = tool_node.invoke(messages, config=NO_GRAPH)
messages.append(observations[0])
print("Observations:", observations)
print("-------------------")
print(messages)

rule("FINAL MESSAGE PRINT")
final = model_with_tools.invoke (messages)
print(final.text)