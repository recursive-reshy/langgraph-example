from dotenv import load_dotenv
# Typing
from typing import Annotated, Literal
from typing_extensions import TypedDict
# Data validation
from pydantic import BaseModel, Field
# Langgraph
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model

load_dotenv()

llm = init_chat_model( "anthropic:claude-3-5-sonnet-latest" )

# State is defining the type of information that the graph will process
class State( TypedDict ):
    # messages is of type list and add_messages is a function that adds messages to the list
    messages: Annotated[ list, add_messages ]

graph_builder = StateGraph( State )

# Nodes typically check and / or modify the state
# Chatbot node
def chatbot( state: State ):
    return { "messages": [ llm.invoke( state[ "messages" ] ) ] }

# Construct the graph by adding nodes and edges
graph_builder.add_node( "chatbot", chatbot )
# Add edge from START to chatbot
graph_builder.add_edge( START, "chatbot" )
# Add edge from chatbot to END
graph_builder.add_edge( "chatbot", END )

# After the nodes are added, compile the graph so that it can be run
graph = graph_builder.compile()

user_input = input( "Enter a message: " )

# Initial state is the messages list
state = graph.invoke( { 
    "messages": [ 
        { "role": "user", "content": user_input }
    ]
} )

print( state[ "messages" ][ -1 ].content )