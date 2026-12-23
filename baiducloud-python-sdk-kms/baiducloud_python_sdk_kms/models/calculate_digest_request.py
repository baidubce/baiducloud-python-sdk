"""
Request entity for CalculateDigestRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CalculateDigestRequest(AbstractModel):
    """
    Request entity for CalculateDigestRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, key_id, message, algorithm, message_num, message_sum, hash_context_in=None):
        """
        Initialize CalculateDigestRequest request entity.

        :param key_id: CMK ID。
        :type key_id: str (required)

        :param message: Base64 编码消息，官网说明长度不超过 4096。
        :type message: str (required)

        :param algorithm: 杂凑算法；官网当前仅支持 `SM3`。
        :type algorithm: str (required)

        :param message_num: 当前数据包编号。
        :type message_num: int (required)

        :param message_sum: 数据包总数。
        :type message_sum: int (required)

        :param hash_context_in: 上一个数据包返回的上下文。
        :type hash_context_in: str (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.message = message
        self.algorithm = algorithm
        self.message_num = message_num
        self.message_sum = message_sum
        self.hash_context_in = hash_context_in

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
        if self.message is not None:
            result['message'] = self.message
        if self.algorithm is not None:
            result['algorithm'] = self.algorithm
        if self.message_num is not None:
            result['messageNum'] = self.message_num
        if self.message_sum is not None:
            result['messageSum'] = self.message_sum
        if self.hash_context_in is not None:
            result['hashContextIn'] = self.hash_context_in
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CalculateDigestRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('algorithm') is not None:
            self.algorithm = m.get('algorithm')
        if m.get('messageNum') is not None:
            self.message_num = m.get('messageNum')
        if m.get('messageSum') is not None:
            self.message_sum = m.get('messageSum')
        if m.get('hashContextIn') is not None:
            self.hash_context_in = m.get('hashContextIn')
        return self
