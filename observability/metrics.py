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

image_loading = Counter(
    name="images_load_count",
    documentation= "Total images that have been loaded and converted into a numpy array",
    labelnames=["status"]
)

image_grayscale_count = Counter(
    name="grayscale-convert-image",
    documentation="Number of times an image has been converted into grayscale",
    labelnames=["status"]
)

image_fix_orientation_count = Counter(
    name="fix-image-orientation",
    documentation="A count of how many times the image's orientation has been fixed",
    labelnames=["status"]
)

image_change_contrast = Counter(
    name="change-image-contrast",
    documentation = "Count of the times an image's contrast has been changed",
    labelnames=["status"]
)


# Gauge
# Histogram