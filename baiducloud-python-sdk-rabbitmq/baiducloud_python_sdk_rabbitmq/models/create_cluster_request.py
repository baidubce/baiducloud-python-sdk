"""
Request entity for CreateClusterRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateClusterRequest(AbstractModel):
    """
    Request entity for CreateClusterRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        name,
        provisioned,
        description=None,
        mode=None,
        type=None,
        tags=None,
        tags_tag_key=None,
        tags_tag_value=None,
    ):
        """
        Initialize CreateClusterRequest request entity.

        :param name: name parameter
        :type name: str (required)

        :param description: 集群描述。
        :type description: str (optional)

        :param mode: 部署模式。默认 `HP`，使用 1 个子网。`HA` 使用 2～3 个不同子网，建议分布在不同可用区。
        :type mode: str (optional)

        :param type: 集群类型。当前仅支持 `PROVISIONED`，默认值为 `PROVISIONED`。
        :type type: str (optional)

        :param provisioned: 集群配置，详见下表。
        :type provisioned: object (required)

        :param tags: 绑定到集群的标签列表。每个标签必须同时包含 `tagKey` 和 `tagValue`。
        :type tags: List[object] (optional)

        :param tags_tag_key: 标签键。传入标签时必填，不能为空字符串或仅包含空白字符。
        :type tags_tag_key: str (optional)

        :param tags_tag_value: 标签值。传入标签时必填，允许空字符串，不能为 `null`。
        :type tags_tag_value: str (optional)
        """
        super().__init__()
        self.name = name
        self.description = description
        self.mode = mode
        self.type = type
        self.provisioned = provisioned
        self.tags = tags
        self.tags_tag_key = tags_tag_key
        self.tags_tag_value = tags_tag_value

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
            result['provisioned'] = self.provisioned
        if self.tags is not None:
            result['tags'] = self.tags
        if self.tags_tag_key is not None:
            result['tags[].tagKey'] = self.tags_tag_key
        if self.tags_tag_value is not None:
            result['tags[].tagValue'] = self.tags_tag_value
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
            self.provisioned = m.get('provisioned')
        if m.get('tags') is not None:
            self.tags = m.get('tags')
        if m.get('tags[].tagKey') is not None:
            self.tags_tag_key = m.get('tags[].tagKey')
        if m.get('tags[].tagValue') is not None:
            self.tags_tag_value = m.get('tags[].tagValue')
        return self
