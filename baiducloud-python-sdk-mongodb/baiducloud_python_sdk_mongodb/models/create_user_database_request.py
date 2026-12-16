"""
Request entity for CreateUserDatabaseRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateUserDatabaseRequest(AbstractModel):
    """
    Request entity for CreateUserDatabaseRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, instance_id, name, collection_name, description=None):
        """
        Initialize CreateUserDatabaseRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param name: name parameter
        :type name: str (required)

        :param collection_name: 集合名称。为确保数据库成功创建，需在创建数据库时必须创建一个collection
        :type collection_name: str (required)

        :param description: 数据库备注信息
        :type description: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.name = name
        self.collection_name = collection_name
        self.description = description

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
        if self.collection_name is not None:
            result['collectionName'] = self.collection_name
        if self.description is not None:
            result['description'] = self.description
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateUserDatabaseRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('collectionName') is not None:
            self.collection_name = m.get('collectionName')
        if m.get('description') is not None:
            self.description = m.get('description')
        return self
