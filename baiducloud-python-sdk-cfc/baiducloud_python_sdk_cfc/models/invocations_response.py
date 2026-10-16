"""Response entity for invoking a CFC function."""

from baiducloud_python_sdk_core.bce_response import BceStreamResponse


class InvocationsResponse(BceStreamResponse):
    """Raw function result stream and invocation response headers."""

    def __init__(self):
        BceStreamResponse.__init__(self)

    @property
    def function_error(self):
        """Return the function error response header.

        :return: Function error value, or ``None`` when the header is absent
        :rtype: str or None
        """

        return self.metadata.get('x-bce-function-error')

    @property
    def log_result(self):
        """Return the base64-encoded function log response header.

        :return: Function log result, or ``None`` when the header is absent
        :rtype: str or None
        """

        return self.metadata.get('x-bce-log-result')
