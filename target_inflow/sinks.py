"""Inflow target sink class, which handles writing streams."""


from target_inflow.client import InflowSink

class FallbackSink(InflowSink):
    """Inflow target sink class."""

    @property
    def name(self) -> str:
        return self.stream_name

    @property
    def endpoint(self) -> str:
        return f"/{self.stream_name}"

    def preprocess_record(self, record: dict, context: dict) -> None:
        """Process the record."""
        return record
