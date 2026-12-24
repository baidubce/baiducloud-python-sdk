"""
CodeStorage information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CodeStorage(AbstractModel):
    """
    CodeStorage
    """

    def __init__(self, location=None, repository_type=None):
        """
        Initialize CodeStorage instance.

        :param location: 函数代码包的临时下载地址。
        :type location: str (optional)

        :param repository_type: 代码仓库类型，未指定时为空字符串。
        :type repository_type: str (optional)
        """
        super().__init__()
        self.location = location
        self.repository_type = repository_type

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
        :rtype: CodeStorage

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Location') is not None:
            self.location = m.get('Location')
        if m.get('RepositoryType') is not None:
            self.repository_type = m.get('RepositoryType')
        return self
