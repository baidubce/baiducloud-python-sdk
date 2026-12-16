"""
Request entity for BindUnbindTagsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_mongodb.models.tag import Tag


class BindUnbindTagsRequest(AbstractModel):
    """
    Request entity for BindUnbindTagsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, action, db_instance_id, tags):
        """
        Initialize BindUnbindTagsRequest request entity.

        :param action: action parameter
        :type action: str (required)

        :param db_instance_id: MongoDB 实例 ID
        :type db_instance_id: str (required)

        :param tags: 要绑定、解绑的标签信息
        :type tags: List[Tag] (required)
        """
        super().__init__()
        self.action = action
        self.db_instance_id = db_instance_id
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
        if self.db_instance_id is not None:
            result['dbInstanceId'] = self.db_instance_id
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
        :rtype: BindUnbindTagsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('tags') is not None:
            self.tags = [Tag().from_dict(i) for i in m.get('tags')]
        return self
