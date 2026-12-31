# ai-receipt-parser-expense-analyzer
An application that can parse receipts, and answer questions from users in relation to their expenses

![Demo](docs/images/demo.gif)

## System Architecture

The application uses a Telegram bot as its primary user interface. Incoming messages are classified by type and routed into two independent workflows:

1. **Receipt Processing:** Validates uploaded receipt images, extracts structured expense data using a multimodal LLM, validates the extracted information, and requests user confirmation before persisting the data.

![System Architecture](docs/images/system_architecture.png)

## Features
1. Receipt image processing and information extraction
2. Receipt validation
3. User confirmation of AI powered receipt extracted details
4. Receipt data storage into 3 tables:
    1. Image Receipt - The image of receipt
    2. Receipts - General Receipt information such as purchase data and store name
    3. Expenses - Detailed information of all expenses made in each receipt

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend Development |
| Telegram Bot API | User Interface | 
| Deepseek | OCR and Text Extraction |
| Langchain | LLM Integration |
| PostgreSQL / Supabase | Database |
| SQL Alchemy | ORM database Operations | 
| Docker | Containerization |
| Pytest | Unit and Integration Testing |
| Open Telemetry | Tracing |
| Prometheus | Metrics Collection | 

## Running the Application

Before running the application, make sure you have the following:

1. **Telegram Bot Token:** Create a Telegram bot using [BotFather](https://t.me/BotFather) and obtain your bot token.
2. **Supabase Credentials:** Create a Supabase project and obtain the required database credentials.
3. **DeepSeek API Key:** Create a[DeepSeek API Key](https://platform.deepseek.com/).
4. **Environment Variables:** Add the required credentials and configuration variables to your `.env` file.
5. **Docker:** Build and start the Docker containers using Docker Compose.

Make sure your `.env` file is properly configured before starting the application.

## Interacting with the Telegram Bot
1. Send an uploaded receipt
2. Wait for the AI to process and reply with all the receipt information
3. Confirm or Reject the receipt information extracted by the AI

## Testing

Before running the tests, ensure that the services are running.

**Run all tests (unit and integration):**

```bash
python -m pytest -v
```

**Run integration tests only:**

```bash
python -m pytest -v -m "integration"
```

**Run unit tests only:**

```bash
python -m pytest -v -m "not integration"
```

## Checking for app metrics
1. Use this link for [querying app metrics](http://localhost:9090/targets)
2. Logs of metrics can be found [here](http://localhost:8000/metrics) 

## Future Improvements
- [] Add a filter to check if the photo is a real receipt or not
- [] Add Grafana for metrics dashboard
- [] Support multiple users for data isolation
- [] Add expense analysis
- [] Add hashing to photos to remove any photo duplicates