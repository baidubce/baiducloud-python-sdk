"""
Code information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Code(AbstractModel):
    """
    Code
    """

    def __init__(self, zip_file=None, bos_bucket=None, bos_object=None):
        """
        Initialize Code instance.

        :param zip_file: Base64 编码的 ZIP 代码包。使用此字段时省略 BosBucket 和 BosObject。
        :type zip_file: str (optional)

        :param bos_bucket: 存放代码包的 BOS 存储桶，与 BosObject 一起填写。
        :type bos_bucket: str (optional)

        :param bos_object: 存储桶中 ZIP 代码包的对象键。
        :type bos_object: str (optional)
        """
        super().__init__()
        self.zip_file = zip_file
        self.bos_bucket = bos_bucket
        self.bos_object = bos_object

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
        if self.zip_file is not None:
            result['ZipFile'] = self.zip_file
        if self.bos_bucket is not None:
            result['BosBucket'] = self.bos_bucket
        if self.bos_object is not None:
            result['BosObject'] = self.bos_object
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Code

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('ZipFile') is not None:
            self.zip_file = m.get('ZipFile')
        if m.get('BosBucket') is not None:
            self.bos_bucket = m.get('BosBucket')
        if m.get('BosObject') is not None:
            self.bos_object = m.get('BosObject')
        return self
