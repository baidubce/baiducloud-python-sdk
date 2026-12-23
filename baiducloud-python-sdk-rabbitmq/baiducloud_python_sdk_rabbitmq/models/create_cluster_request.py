"""
Request entity for CreateClusterRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_rabbitmq.models.provisioned import Provisioned
from baiducloud_python_sdk_rabbitmq.models.tag import Tag


class CreateClusterRequest(AbstractModel):
    """
    Request entity for CreateClusterRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, name, provisioned, description=None, mode=None, type=None, tags=None):
        """
        Initialize CreateClusterRequest request entity.

        :param name: name parameter
        :type name: str (required)

        :param description: 集群描述。
        :type description: str (optional)

        :param mode: 部署模式。默认 `HP`，使用 1 个子网。`HA` 使用 2～3 个不同子网，建议分布在不同可用区。
        :type mode: str (optional)

        :param type: 集群类型，当前仅支持 `PROVISIONED`，可省略。
        :type type: str (optional)

        :param provisioned: provisioned parameter
        :type provisioned: Provisioned (required)

        :param tags: 要绑定的标签列表。每个标签都必须提供 `tagKey` 和 `tagValue`。
        :type tags: List[Tag] (optional)
        """
        super().__init__()
        self.name = name
        self.description = description
        self.mode = mode
        self.type = type
        self.provisioned = provisioned
        self.tags = tags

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
        if self.mode is not None:
            result['mode'] = self.mode
        if self.type is not None:
            result['type'] = self.type
        if self.provisioned is not None:
            result['provisioned'] = self.provisioned.to_dict()
        if self.tags is not None:
            result['tags'] = [i.to_dict() for i in self.tags]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateClusterRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('provisioned') is not None:
            self.provisioned = Provisioned().from_dict(m.get('provisioned'))
        if m.get('tags') is not None:
            self.tags = [Tag().from_dict(i) for i in m.get('tags')]
        return self
