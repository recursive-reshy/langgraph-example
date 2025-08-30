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

class MessageClassifier( BaseModel):
    # Literal is a Enumeration of possible values
    message_type: Literal[ "emotional", "logical" ] = Field(
        ...,
        description="Classify if the message requires an emotional or logical response"
    )

# State is defining the type of information that the graph will process
class State( TypedDict ):
    # messages is of type list and add_messages is a function that adds messages to the list
    messages: Annotated[ list, add_messages ]
    message_type: str | None

# Nodes typically check and / or modify the state
# Nodes
def classify_message( state: State ):
    last_message = state[ "messages" ][ -1 ]
    # Create a version of the LLM that can return a structured output of MessageClassifier
    classifier_llm = llm.with_structured_output( MessageClassifier )

    result = classifier_llm.invoke( [
        { "role": "system", 
          "content": """
            You are a message classifier. You will be given a message and you will need to classify if it requires an emotional or logical response.
            Classify the use message as either:
            - 'emotional': if it asks for emotional support, therapy, deals with feelings or personal issues
            - 'logical': if it asks for facts, information, logical analysis or practical solutions
          """
        },
        { "role": "user",
          "content": last_message.content
        }
    ] )

    print( result )

    return { "message_type": result.message_type }

def router( state: State ):
    # Get the message type from the state or default to logical
    message_type = state.get( "message_type", "logical" )
    if( message_type == "emotional" ):
        return { "next": "therapist" }
    else:
        return { "next": "logical" }

def therapist_agent( state: State ):
    last_message = state[ "messages" ][ -1 ]

    messages = [
        { "role": "system",
          "content": """
            You are a compassionate therapist. Focus on the emotional aspects of the user's message.
            Show empathy, validate their feelings and help them process their emotions.
            Ask thoughtful questions to help them explore their feelings more deeply.
            Avoid giving logical solutions unless explicitly asked.
          """
        },
        { "role": "user",
          "content": last_message.content
        }
    ]

    reply = llm.invoke( messages )

    print( reply )

    return { "messages": [ { "role": "assistant", "content": reply.content } ] }

def logical_agent( state: State ):
    last_message = state[ "messages" ][ -1 ]

    messages = [
        { "role": "system",
          "content": """
            You are a purely logical agent. Focus only on the facts and information.
            Provide clear, concise answers based on logic and evidence.
            Do not address emotions or provide emotional support.
            Be direct and straightforward in your responses.
          """
        },
        { "role": "user",
          "content": last_message.content
        }
    ]

    reply = llm.invoke( messages )

    print( reply )

    return { "messages": [ { "role": "assistant", "content": reply.content } ] }

graph_builder = StateGraph( State )

# Construct the graph by adding nodes and edges
graph_builder.add_node( "classify_message", classify_message )
graph_builder.add_node( "router", router )
graph_builder.add_node( "therapist_agent", therapist_agent )
graph_builder.add_node( "logical_agent", logical_agent )

# Add nodes to the graph
graph_builder.add_edge( START, "classify_message" )
graph_builder.add_edge( "classify_message", "router" )
# Conditional edges
graph_builder.add_conditional_edges( 
    "router", 
    lambda state: state.get( "next" ),
    { "therapist": "therapist_agent", "logical": "logical_agent" }
)
graph_builder.add_edge( "therapist_agent", END )
graph_builder.add_edge( "logical_agent", END )

# After the nodes are added, compile the graph so that it can be runS
graph = graph_builder.compile()

def run_chatbot():
    state = { "messages": [], "message_type": None }

    while True:
        user_input = input( "Message: " )
        if user_input.lower() == "exit":
            print( "Exiting..." )
            break

        state[ "messages" ] = state.get( "messages", [] ) + [ { "role": "user", "content": user_input } ]

        state = graph.invoke( state )

        if state.get( "messages" ) and len( state[ "messages" ] ) > 0:
            last_message = state[ "messages" ][ -1 ]
            print( f"Assistant: {last_message.content}" )

if __name__ == "__main__":
    run_chatbot()   