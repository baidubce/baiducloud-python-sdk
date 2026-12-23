"""
Request entity for EnableRotationRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EnableRotationRequest(AbstractModel):
    """
    Request entity for EnableRotationRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, key_id, rotate_cycle):
        """
        Initialize EnableRotationRequest request entity.

        :param key_id: CMK ID。
        :type key_id: str (required)

        :param rotate_cycle: `0` 表示关闭；7–365 表示轮转周期（天）。
        :type rotate_cycle: int (required)
        """
        super().__init__()
        self.key_id = key_id
        self.rotate_cycle = rotate_cycle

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
        if self.rotate_cycle is not None:
            result['rotateCycle'] = self.rotate_cycle
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EnableRotationRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('rotateCycle') is not None:
            self.rotate_cycle = m.get('rotateCycle')
        return self
