"""
Response model for DescribeServicePodGroupsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_aihc.models.ins_group_status import InsGroupStatus


class DescribeServicePodGroupsResponse(BceResponse):
    """
    DescribeServicePodGroupsResponse
    """

    def __init__(
        self, request_id=None, resource_pool_id=None, resource_pool_name=None, queue_name=None, service_pod_groups=None
    ):
        """
        Initialize DescribeServicePodGroupsResponse response.

        :param request_id: 请求唯一标识
        :type request_id: str (optional)

        :param resource_pool_id: 资源池ID
        :type resource_pool_id: str (optional)

        :param resource_pool_name: 资源池名称
        :type resource_pool_name: str (optional)

        :param queue_name: 队列
        :type queue_name: str (optional)

        :param service_pod_groups: 服务实例组列表
        :type service_pod_groups: List[InsGroupStatus] (optional)
        """
        super().__init__()
        self.request_id = request_id
        self.resource_pool_id = resource_pool_id
        self.resource_pool_name = resource_pool_name
        self.queue_name = queue_name
        self.service_pod_groups = service_pod_groups

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.resource_pool_id is not None:
            result['resourcePoolId'] = self.resource_pool_id
        if self.resource_pool_name is not None:
            result['resourcePoolName'] = self.resource_pool_name
        if self.queue_name is not None:
            result['queueName'] = self.queue_name
        if self.service_pod_groups is not None:
            result['servicePodGroups'] = [i.to_dict() for i in self.service_pod_groups]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeServicePodGroupsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('resourcePoolId') is not None:
            self.resource_pool_id = m.get('resourcePoolId')
        if m.get('resourcePoolName') is not None:
            self.resource_pool_name = m.get('resourcePoolName')
        if m.get('queueName') is not None:
            self.queue_name = m.get('queueName')
        if m.get('servicePodGroups') is not None:
            self.service_pod_groups = [InsGroupStatus().from_dict(i) for i in m.get('servicePodGroups')]
        return self
