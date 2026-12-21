"""
Request entity for DeleteFileResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class DeleteFileResponse(BceResponse):
    """
    DeleteFileResponse
    """

    def __init__(self, ok=None):
        """
        Initialize DeleteFileResponse response.

        :param ok: 成功时为 true。
        :type ok: bool (optional)
        """
        super().__init__()
        self.ok = ok

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.ok is not None:
            result['ok'] = self.ok
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DeleteFileResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('ok') is not None:
            self.ok = m.get('ok')
        return self
