"""Response model for the available region list."""

import json

from baiducloud_python_sdk_core.bce_response import BceResponse


class QueryRegionResponse(BceResponse):
    """Available region identifiers and HTTP response metadata."""

    def __init__(self, regions=None):
        """Initialize the response with an optional list of region identifiers."""
        super().__init__()
        self.regions = regions

    def to_dict(self):
        """Return the SDK representation of the regions and metadata."""
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.regions is not None:
            result['regions'] = self.regions
        return result

    def from_dict(self, m):
        """Populate the model from its SDK dictionary representation."""
        if m is not None and m.get('regions') is not None:
            self.regions = m['regions']
        return self

    @staticmethod
    def _parse_body(http_response, response):
        """Read the top-level JSON array into the response model."""
        try:
            body = http_response.read()
            if body:
                regions = json.loads(body)
                if not isinstance(regions, list):
                    raise ValueError('Expected a JSON array of region identifiers')
                response.regions = regions
        finally:
            http_response.close()
        return True
