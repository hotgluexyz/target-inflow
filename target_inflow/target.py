"""Inflow target class."""

from typing import Type
from target_hotglue.target import TargetHotglue
from singer_sdk import typing as th
from singer_sdk.sinks import Sink

from target_inflow.sinks import (
    FallbackSink,
)

class TargetInflow(TargetHotglue):
    """Sample target for Inflow."""

    name = "target-inflow"
    SINK_TYPES = [FallbackSink]
    config_jsonschema = th.PropertiesList(
        th.Property(
            "api_key",
            th.StringType,
            required=True,
        ),
        th.Property(
            "company_id",
            th.StringType,
            required=True,
        ),
    ).to_dict()

    def get_sink_class(self, stream_name: str) -> Type[Sink]:
        """Always return FallbackSink for any stream (dynamic routing)."""
        return FallbackSink

if __name__ == "__main__":
    TargetInflow.cli()