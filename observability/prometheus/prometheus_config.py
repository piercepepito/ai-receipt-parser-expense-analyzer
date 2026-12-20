from prometheus_client import start_http_server

import config

def initialize_prometheus():
    start_http_server(port=config.prometheus_metrics_port)