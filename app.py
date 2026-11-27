
# Imports
import os
import json
import sqlite3
import gradio as gr

from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv(override=True)

google_api_key = os.getenv("GOOGLE_API_KEY")

GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

gemini = OpenAI(
    base_url=GEMINI_BASE_URL,
    api_key=google_api_key
)

MODEL = "gemini-3.5-flash-lite"

DB = "prices.db"

system_message = """
You are a helpful assistant for an Airline called FlightAI.
Give short, courteous answers, no more than 1 sentence.
Always be accurate. If you don't know the answer, say so.
"""

# Tool function
def get_ticket_price(city):
    print(f"DATABASE TOOL CALLED: Getting price for {city}", flush=True)

    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT price FROM prices WHERE city = ?",
            (city.lower(),)
        )

        result = cursor.fetchone()

        return (
            f"Ticket price to {city} is ${result[0]}"
            if result
            else "No price data available for this city"
        )


# Function calling definition
price_function = {
    "name": "get_ticket_price",
    "description": "Get the price of a return ticket to the destination city.",
    "parameters": {
        "type": "object",
        "properties": {
            "destination_city": {
                "type": "string",
                "description": "The city that the customer wants to travel to"
            }
        },
        "required": ["destination_city"],
        "additionalProperties": False
    }
}

tools = [
    {
        "type": "function",
        "function": price_function
    }
]


# Handle tool calls
def handle_tools_calls(message):

    responses = []

    for tool_call in message.tool_calls:

        if tool_call.function.name == "get_ticket_price":

            arguments = json.loads(tool_call.function.arguments)

            city = arguments.get("destination_city")

            price_details = get_ticket_price(city)

            responses.append({
                "role": "tool",
                "content": price_details,
                "tool_call_id": tool_call.id
            })

    return responses


# Main chatbot function
def chat(message, history):

    messages = [
        {"role": "system", "content": system_message}
    ]

    messages.extend(history)

    messages.append({
        "role": "user",
        "content": message
    })

    response = gemini.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=tools
    )

    while response.choices[0].finish_reason == "tool_calls":

        response_message = response.choices[0].message

        messages.append(
            response_message.model_dump(exclude_none=True)
        )

        tool_responses = handle_tools_calls(response_message)

        messages.extend(tool_responses)

        response = gemini.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools
        )

    return response.choices[0].message.content


# Gradio interface
gr.ChatInterface(
    fn=chat,
    type="messages"
).launch()




