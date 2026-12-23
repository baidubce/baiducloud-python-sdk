"""Preserve exact values for OpenAPI number/decimal fields."""

from decimal import Decimal

import json


def _convert(value, shape, defs=None):
    """Convert decimal fields according to the response schema and its recursive definitions."""
    if isinstance(shape, dict) and '$shape' in shape:
        return _convert(value, shape.get('$shape'), shape.get('$defs') or defs)
    if isinstance(shape, dict) and '$ref' in shape:
        ref = shape.get('$ref')
        if defs and ref in defs:
            return _convert(value, defs[ref], defs)
        return _convert(value, None, defs)
    if shape == 'decimal':
        return Decimal(str(value)) if value is not None else None
    if isinstance(value, dict):
        if isinstance(shape, dict):
            return {key: _convert(item, shape.get(key), defs) for key, item in value.items()}
        item_shape = shape[0] if isinstance(shape, list) and shape else None
        return {key: _convert(item, item_shape, defs) for key, item in value.items()}
    if isinstance(value, list):
        item_shape = shape[0] if isinstance(shape, list) and shape else None
        return [_convert(item, item_shape, defs) for item in value]
    # Keep the default float semantics for ordinary number fields in the same response.
    return float(value) if isinstance(value, Decimal) else value


def response_parser(shape):
    """Build a JSON response parser that preserves decimal precision.

    :param shape: Schema identifying decimal fields in objects, lists and maps.
    :return: A callback that populates the SDK response and closes the HTTP response.
    """

    def parse(http_response, response):
        """Read the JSON body into the SDK response and return True on success."""
        try:
            body = http_response.read()
            if body:
                data = _convert(json.loads(body, parse_float=Decimal), shape)
                if not isinstance(data, dict) or isinstance(shape, list):
                    response.body = data
                    response.raw_data = body.decode('utf-8') if isinstance(body, bytes) else body
                    return True
                response.from_dict(data)
            return True
        finally:
            http_response.close()

    return parse
