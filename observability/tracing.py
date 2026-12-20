from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor, ConsoleSpanExporter

def configure_tracing():
    """
    """
    #configuration of tracer
    provider = TracerProvider()

    #where to put the output
    processor = SimpleSpanProcessor(
        ConsoleSpanExporter()
    )

    provider.add_span_processor(processor)

    #register tracer configuration to tracer
    trace.set_tracer_provider(provider)

def get_current_trace_id() -> str | None:
    """
    OpenTelemetry returns a 128 bit, and should be converted into a hexadecimal string to be placed inside the log

    Returns:
        str: a 32 hexadecimal string
    """
    current_span = trace.get_current_span()
    span_context = current_span.get_span_context()

    if not span_context.is_valid:
        return None

    trace_id = format(
        span_context.trace_id,
        "032x"
    )

    return trace_id
