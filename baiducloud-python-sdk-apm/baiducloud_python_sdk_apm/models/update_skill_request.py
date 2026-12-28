"""
Request entity for UpdateSkillRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateSkillRequest(AbstractModel):
    """
    Request entity for UpdateSkillRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, id, description, file):
        """
        Initialize UpdateSkillRequest request entity.

        :param id: Skill ID。
        :type id: str (required)

        :param description: 新的 Skill 描述，整体覆盖原描述，不能为空，最多 1000 字节。
        :type description: str (required)

        :param file: Non-empty ZIP up to 10 MiB. The caller closes the binary stream.
        :type file: bytes, bytearray or binary stream (required)
        """
        super().__init__()
        self.id = id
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
        if self.id is not None:
            result['id'] = self.id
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
        :rtype: UpdateSkillRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('file') is not None:
            self.file = m.get('file')
        return self
