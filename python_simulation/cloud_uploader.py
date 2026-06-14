import requests


class ThingSpeakUploader:

    def __init__(self, api_key):

        self.api_key = api_key

    def _status_to_numeric(
        self,
        status
    ):

        status_map = {

            "EMPTY": 0,

            "PARTIALLY FILLED": 1,

            "FULL": 2
        }

        return status_map.get(
            status,
            0
        )

    def upload(
        self,
        distance,
        fill_percentage,
        status,
        collection_required
    ):

        numeric_status = (
            self._status_to_numeric(
                status
            )
        )

        payload = {

            "api_key": self.api_key,

            "field1": distance,

            "field2": fill_percentage,

            "field3": numeric_status,

            "field4": int(
                collection_required
            )
        }

        try:

            response = requests.get(
                "https://api.thingspeak.com/update",
                params=payload,
                timeout=10
            )

            return (
                response.status_code == 200
            )

        except Exception:

            return False