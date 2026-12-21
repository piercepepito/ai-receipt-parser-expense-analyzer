from prometheus_client import Counter

# Counter
telegram_received_messages = Counter(
    name= "telegram_messages_recieved_total",
    documentation="Number of times telegram bot receieved a message",
    labelnames=["message_type"]
)

telegram_buttons = Counter(
    name="telegram_buttons_clicked",
    documentation = "Total times the buttons in telegram are clicked"
)


# Gauge
# Histogram