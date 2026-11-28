# ✈️ FlightAI – Airline Assistant Chatbot

FlightAI is an AI-powered airline customer support chatbot built using Python, Google's Gemini API, and Gradio. It uses **LLM Function Calling (Tool Calling)** to retrieve flight ticket prices from a local SQLite database and provide responses to users through a conversational interface.

## 🚀 Features

- **AI-Powered Conversations:** Uses Google's Gemini model to understand user queries and generate responses.
- **Function Calling:** Allows the LLM to identify when a flight price lookup is required and invoke the appropriate Python function.
- **SQLite Database Integration:** Retrieves destination-specific ticket prices from a local SQLite database.
- **Interactive Chat Interface:** Provides a simple conversational interface using Gradio.
- **Contextual Responses:** Returns information from the database through the LLM to generate user-friendly answers.

## 🛠️ Technologies Used

- **Python** – Core programming language
- **Google Gemini API** – Large Language Model integration
- **OpenAI Python SDK** – Communicating with Gemini through its OpenAI-compatible API
- **Function Calling** – Connecting LLM requests with Python functions
- **SQLite** – Storing and retrieving flight ticket prices
- **Gradio** – Building the chatbot interface
- **Python-dotenv** – Managing environment variables

## ⚙️ How It Works

1. The user sends a message through the Gradio chat interface.
2. The message and conversation history are passed to the Gemini model.
3. The model determines whether the user's request requires a flight price lookup.
4. If necessary, Gemini requests the `get_ticket_price` function through tool calling.
5. Python executes the function and retrieves the requested price from the SQLite database.
6. The tool result is returned to Gemini.
7. Gemini generates a conversational response for the user.

## 📂 Project Structure

```text
airline-assistant/
│
├── app.py
├── create_database.py
├── prices.db
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 🔧 Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd airline-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API key

Create a `.env` file in the project root directory:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

### 5. Create the database (if needed)

```bash
python create_database.py
```

### 6. Run the application

```bash
python app.py
```

The Gradio interface will launch locally, allowing you to interact with FlightAI.

## 📸 Screenshots

### Chatbot Interface

![FlightAI Chatbot](screenshots/chatbot-interface.png)

### Flight Price Lookup

![FlightAI Price Lookup](screenshots/price-lookup.png)

## 📌 Current Limitations

- Flight ticket prices are stored in a local SQLite database and are sample prices for demonstration purposes.
- The application does not connect to live airline pricing or booking services.
- Flight booking and payment functionality are not implemented.

## 🎯 Learning Outcomes

Through this project, I explored:

- Integrating Large Language Models into Python applications.
- Implementing function calling using an LLM API.
- Connecting LLMs with external Python functions.
- Retrieving structured information using SQL and SQLite.
- Building interactive AI applications using Gradio.

---

**Note:** This project was developed as a hands-on learning exercise while exploring LLM application development and tool calling.