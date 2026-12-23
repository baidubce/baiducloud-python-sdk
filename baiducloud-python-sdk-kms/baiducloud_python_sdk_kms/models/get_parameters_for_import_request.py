"""
Request entity for GetParametersForImportRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class GetParametersForImportRequest(AbstractModel):
    """
    Request entity for GetParametersForImportRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, key_id, wrapping_algorithm, wrapping_key_spec, public_key_encoding=None):
        """
        Initialize GetParametersForImportRequest request entity.

        :param key_id: 已创建且等待导入材料的 CMK ID。
        :type key_id: str (required)

        :param wrapping_algorithm: 包装算法；官网示例为 `RSAES_PKCS1_V1_5`。
        :type wrapping_algorithm: str (required)

        :param wrapping_key_spec: 包装公钥规格；官网示例为 `RSA_2048`。
        :type wrapping_key_spec: str (required)

        :param public_key_encoding: 公钥编码：`RAW_HEX`（官网默认）、`BASE64` 或 `PEM`。CLI schema 不设置默认值。
        :type public_key_encoding: str (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.wrapping_algorithm = wrapping_algorithm
        self.wrapping_key_spec = wrapping_key_spec
        self.public_key_encoding = public_key_encoding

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
        if self.wrapping_algorithm is not None:
            result['wrappingAlgorithm'] = self.wrapping_algorithm
        if self.wrapping_key_spec is not None:
            result['wrappingKeySpec'] = self.wrapping_key_spec
        if self.public_key_encoding is not None:
            result['publicKeyEncoding'] = self.public_key_encoding
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetParametersForImportRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('wrappingAlgorithm') is not None:
            self.wrapping_algorithm = m.get('wrappingAlgorithm')
        if m.get('wrappingKeySpec') is not None:
            self.wrapping_key_spec = m.get('wrappingKeySpec')
        if m.get('publicKeyEncoding') is not None:
            self.public_key_encoding = m.get('publicKeyEncoding')
        return self
