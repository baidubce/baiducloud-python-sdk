"""
Request entity for DecryptRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DecryptRequest(AbstractModel):
    """
    Request entity for DecryptRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, key_id, ciphertext, algorithm_mode=None):
        """
        Initialize DecryptRequest request entity.

        :param key_id: CMK ID。
        :type key_id: str (required)

        :param ciphertext: Base64 编码密文。
        :type ciphertext: str (required)

        :param algorithm_mode: `CBC` 或 `GCM`；不传时官网称默认为 `CBC`。
        :type algorithm_mode: str (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.ciphertext = ciphertext
        self.algorithm_mode = algorithm_mode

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
        if self.ciphertext is not None:
            result['ciphertext'] = self.ciphertext
        if self.algorithm_mode is not None:
            result['algorithmMode'] = self.algorithm_mode
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DecryptRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('ciphertext') is not None:
            self.ciphertext = m.get('ciphertext')
        if m.get('algorithmMode') is not None:
            self.algorithm_mode = m.get('algorithmMode')
        return self
