"""
ResourcePoolConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ResourcePoolConf(AbstractModel):
    """
    ResourcePoolConf
    """

    def __init__(self, resource_pool_id=None, queue_name=None, resource_pool_type=None, resource_pool_name=None):
        """
        Initialize ResourcePoolConf instance.

        :param resource_pool_id: 必填。资源池ID，对于托管资源池固定值：aihc-serverless
        :type resource_pool_id: str (optional)

        :param queue_name: 必填。队列名
        :type queue_name: str (optional)

        :param resource_pool_type: resource_pool_type attribute
        :type resource_pool_type: str (optional)

        :param resource_pool_name: 选填。资源池名称；全托管资源池无需填写
        :type resource_pool_name: str (optional)
        """
        super().__init__()
        self.resource_pool_id = resource_pool_id
        self.queue_name = queue_name
        self.resource_pool_type = resource_pool_type
        self.resource_pool_name = resource_pool_name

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
        if self.resource_pool_id is not None:
            result['resourcePoolId'] = self.resource_pool_id
        if self.queue_name is not None:
            result['queueName'] = self.queue_name
        if self.resource_pool_type is not None:
            result['resourcePoolType'] = self.resource_pool_type
        if self.resource_pool_name is not None:
            result['resourcePoolName'] = self.resource_pool_name
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ResourcePoolConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('resourcePoolId') is not None:
            self.resource_pool_id = m.get('resourcePoolId')
        if m.get('queueName') is not None:
            self.queue_name = m.get('queueName')
        if m.get('resourcePoolType') is not None:
            self.resource_pool_type = m.get('resourcePoolType')
        if m.get('resourcePoolName') is not None:
            self.resource_pool_name = m.get('resourcePoolName')
        return self
