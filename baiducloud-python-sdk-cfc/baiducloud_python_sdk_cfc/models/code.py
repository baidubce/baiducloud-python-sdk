# -*- coding: utf-8 -*-
"""
Code information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Code(AbstractModel):
    """
    Code
    """

    def __init__(self, zip_file=None, publish=None, bos_bucket=None, bos_object=None,
                 location=None, repository_type=None):
        """
        Initialize Code instance.

        :param zip_file: 您要发布的zip包的 base64-encoded 注意zip包压缩目录的内容，而不是目录本身
        :type zip_file: str (optional)

        :param publish: 是否直接发布版本
        :type publish: bool (optional)

        :param bos_bucket: 若要从bos上传代码，代码存储的Bos bucket
        :type bos_bucket: str (optional)

        :param bos_object: 若要从bos上传代码，代码在bos中的object
        :type bos_object: str (optional)
        """
        super(Code, self).__init__()
        self.zip_file = zip_file
        self.publish = publish
        self.bos_bucket = bos_bucket
        self.bos_object = bos_object
        self.location = location
        self.repository_type = repository_type

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super(Code, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.zip_file is not None:
            result['ZipFile'] = self.zip_file
        if self.publish is not None:
            result['Publish'] = self.publish
        if self.bos_bucket is not None:
            result['BosBucket'] = self.bos_bucket
        if self.bos_object is not None:
            result['BosObject'] = self.bos_object
        if self.location is not None:
            result['Location'] = self.location
        if self.repository_type is not None:
            result['RepositoryType'] = self.repository_type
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
        if m.get('Publish') is not None:
            self.publish = m.get('Publish')
        if m.get('BosBucket') is not None:
            self.bos_bucket = m.get('BosBucket')
        if m.get('BosObject') is not None:
            self.bos_object = m.get('BosObject')
        if m.get('Location') is not None:
            self.location = m.get('Location')
        if m.get('RepositoryType') is not None:
            self.repository_type = m.get('RepositoryType')
        return self
