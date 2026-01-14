
from target_hotglue.client import HotglueSink

class InflowSink(HotglueSink):
    """Inflow target sink class."""

    @property
    def http_headers(self) -> dict:
        """Return the http headers needed."""
        api_key = self.config.get('api_key')
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Accept": "application/json;version=2025-06-24",
        }
        return headers

    @property
    def base_url(self) -> str:
        company_id = self.config.get('company_id')
        return f"https://cloudapi.inflowinventory.com/{company_id}"

    def upsert_record(self, record: dict, context: dict):
        method = "POST"

        if record.get("salesOrderId"):
            method = "PUT"

        response = self.request_api(method, request_data=record)
        id = response.json().get("salesOrderId")
        return id, True, dict()
