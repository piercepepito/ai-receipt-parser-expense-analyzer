from prometheus_client import Counter

# Counter
telegram_received_messages = Counter(
    name= "telegram_messages_recieved_total",
    documentation="Number of times telegram bot receieved a message"
)
# Gauge
# Histogram