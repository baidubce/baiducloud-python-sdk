"""
Request entity for CreateSkillRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateSkillRequest(AbstractModel):
    """
    Request entity for CreateSkillRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, name, description, file):
        """
        Initialize CreateSkillRequest request entity.

        :param name: Skill 名称，最多 128 个字符，首尾不能有空格，不能包含控制字符。
        :type name: str (required)

        :param description: Skill 描述，最多 1000 字节，更新时整体覆盖。
        :type description: str (required)

        :param file: Skill 压缩包，上传 ZIP 二进制文件，最大 10 MB，文件扩展名不区分大小写。此字段为文件二进制内容。
        :type file: str (required)
        """
        super().__init__()
        self.name = name
        self.description = description
        self.file = file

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
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.file is not None:
            result['file'] = self.file
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateSkillRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('file') is not None:
            self.file = m.get('file')
        return self
