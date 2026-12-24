"""
RoleResourcePoolConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class RoleResourcePoolConf(AbstractModel):
    """
    RoleResourcePoolConf
    """

    def __init__(self, queue_name=None, resource_pool_id=None, resource_pool_type=None):
        """
        Initialize RoleResourcePoolConf instance.

        :param queue_name: 必填。队列ID。所有角色的队列必须在同一个资源池
        :type queue_name: str (optional)

        :param resource_pool_id: 无需填写。由后端根据队列查出并覆盖
        :type resource_pool_id: str (optional)

        :param resource_pool_type: 无需填写。后端固定为serverless
        :type resource_pool_type: str (optional)
        """
        super().__init__()
        self.queue_name = queue_name
        self.resource_pool_id = resource_pool_id
        self.resource_pool_type = resource_pool_type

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
        if self.queue_name is not None:
            result['queueName'] = self.queue_name
        if self.resource_pool_id is not None:
            result['resourcePoolId'] = self.resource_pool_id
        if self.resource_pool_type is not None:
            result['resourcePoolType'] = self.resource_pool_type
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: RoleResourcePoolConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('queueName') is not None:
            self.queue_name = m.get('queueName')
        if m.get('resourcePoolId') is not None:
            self.resource_pool_id = m.get('resourcePoolId')
        if m.get('resourcePoolType') is not None:
            self.resource_pool_type = m.get('resourcePoolType')
        return self
