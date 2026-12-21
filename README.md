# ai-receipt-parser-expense-analyzer
An application that can parse receipts, and answer questions from users in relation to their expenses

## System Architecture

The application uses a Telegram bot as its primary user interface. Incoming messages are classified by type and routed into two independent workflows:

1. **Receipt Processing:** Validates uploaded receipt images, extracts structured expense data using a multimodal LLM, validates the extracted information, and requests user confirmation before persisting the data.
2. **Expense Analysis:** Processes natural-language expense queries, retrieves relevant information from PostgreSQL through controlled SQL queries, and uses an LLM to generate contextual responses.

Receipt persistence is handled through a background processing queue to separate potentially time-consuming operations from Telegram message handling.


![System Architecture](docs/images/system_architecture.png)


Checking for app metrics:
1. Use this link for [http://localhost:9090/targets?utm_source=chatgpt.com](PromQL)
2. Logs of metrics can be found [http://localhost:8000/metrics](here) 