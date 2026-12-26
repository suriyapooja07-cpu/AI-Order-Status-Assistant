
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

from orders import lookup_order_status

# Load API key from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

if not API_KEY:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

# Define the function schema
order_function = types.FunctionDeclaration(
    name="lookup_order_status",
    description="Find the current status of a customer order using its order ID.",
    parameters_json_schema={
        "type": "object",
        "properties": {
            "order_id": {
                "type": "string",
                "description": "The order ID, for example A123"
            }
        },
        "required": ["order_id"]
    }
)

# Register the function as a tool
order_tool = types.Tool(
    function_declarations=[order_function]
)

config = types.GenerateContentConfig(
    tools=[order_tool]
)

# Ask the user for a question
question = input("Ask about your order: ")

# Send the question to Gemini
response = client.models.generate_content(
    model=MODEL,
    contents=question,
    config=config
)

# Display the raw response
print("\n--- RAW GEMINI RESPONSE ---")
print(response)

# Check whether Gemini requested a function call
function_calls = response.function_calls

if function_calls:
    call = function_calls[0]

    print("\n--- FUNCTION CALL ---")
    print("Function name:", call.name)
    print("Arguments:", call.args)

    # Execute the requested Python function
    if call.name == "lookup_order_status":
        result = lookup_order_status(call.args["order_id"])
    else:
        result = {"error": "Unknown function requested."}

    print("\n--- FUNCTION RESULT ---")
    print(result)

    # Send the function result back to Gemini
    function_response = types.Part.from_function_response(
        name=call.name,
        response={"result": result}
    )

    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=question)]
        ),
        response.candidates[0].content,
        types.Content(
            role="user",
            parts=[function_response]
        )
    ]

    final_response = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=config
    )

    print("\n--- FINAL GEMINI ANSWER ---")
    print(final_response.text)

else:
    print("\nGemini did not request an order lookup.")
    print(response.text)
