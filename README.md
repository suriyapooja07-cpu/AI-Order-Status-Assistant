
# AI Order Status Assistant

## Project Overview
An AI-powered Order Status Assistant built using Python and Google Gemini API.

It allows users to ask questions about their orders in natural language. Gemini uses function calling to retrieve order information from a Python function.

## Technologies Used
- Python
- Google Gemini API
- Google GenAI SDK
- python-dotenv

## Features
- Check order status using an order ID.
- Retrieve product and estimated delivery details.
- Handle unknown order IDs.
- Generate natural-language responses using Gemini.
- Automated unit testing.

## Sample Orders
- A123 - Shipped
- B456 - Processing
- C789 - Delivered
- D234 - Out for delivery
- E567 - Cancelled
- F890 - Processing

## Installation

1. Clone the repository.
2. Create a virtual environment:

   python -m venv .venv

3. Activate it on Windows:

   .venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

5. Create a `.env` file in the project folder:

   GEMINI_API_KEY=your_api_key
   GEMINI_MODEL=gemini-2.5-flash

6. Run the application:

   python main.py

## Run Tests

python -m unittest -v test_orders.py

## Security
The API key is stored in `.env` and must never be uploaded to GitHub.
