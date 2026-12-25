"""
ValidationMethodConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ValidationMethodConfig(AbstractModel):
    """
    ValidationMethodConfig
    """

    def __init__(self, enable_crc64_ecma_validation=None, enable_md5_validation=None):
        """
        Initialize ValidationMethodConfig instance.

        :param enable_crc64_ecma_validation: 是否启用CRC64 ECMA校验
        :type enable_crc64_ecma_validation: bool (optional)

        :param enable_md5_validation: 是否启用MD5校验
        :type enable_md5_validation: bool (optional)
        """
        super().__init__()
        self.enable_crc64_ecma_validation = enable_crc64_ecma_validation
        self.enable_md5_validation = enable_md5_validation

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.enable_crc64_ecma_validation is not None:
            result['enableCRC64ECMAValidation'] = self.enable_crc64_ecma_validation
        if self.enable_md5_validation is not None:
            result['enableMD5Validation'] = self.enable_md5_validation
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ValidationMethodConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('enableCRC64ECMAValidation') is not None:
            self.enable_crc64_ecma_validation = m.get('enableCRC64ECMAValidation')
        if m.get('enableMD5Validation') is not None:
            self.enable_md5_validation = m.get('enableMD5Validation')
        return self
