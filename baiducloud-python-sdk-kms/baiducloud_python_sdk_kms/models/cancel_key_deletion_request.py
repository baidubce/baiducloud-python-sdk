"""
Request entity for CancelKeyDeletionRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CancelKeyDeletionRequest(AbstractModel):
    """
    Request entity for CancelKeyDeletionRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, key_id):
        """
        Initialize CancelKeyDeletionRequest request entity.

        :param key_id: CMK ID。
        :type key_id: str (required)
        """
        super().__init__()
        self.key_id = key_id

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.key_id is not None:
            result['keyId'] = self.key_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CancelKeyDeletionRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        return self
