"""
Response model for DescribeServiceResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_aihc.models.service_conf import ServiceConf
from baiducloud_python_sdk_aihc.models.service_status import ServiceStatus
from baiducloud_python_sdk_aihc.models.ins_info import InsInfo


class DescribeServiceResponse(BceResponse):
    """
    DescribeServiceResponse
    """

    def __init__(
        self,
        service=None,
        status=None,
        instances=None,
        creator=None,
        created_at=None,
        updated_at=None,
        request_id=None,
    ):
        """
        Initialize DescribeServiceResponse response.

        :param service: service field
        :type service: ServiceConf (optional)

        :param status: status field
        :type status: ServiceStatus (optional)

        :param instances: instances field
        :type instances: List[InsInfo] (optional)

        :param creator: 创建人
        :type creator: str (optional)

        :param created_at: 创建时间
        :type created_at: int (optional)

        :param updated_at: 更新时间
        :type updated_at: int (optional)

        :param request_id: 请求Id
        :type request_id: str (optional)
        """
        super().__init__()
        self.service = service
        self.status = status
        self.instances = instances
        self.creator = creator
        self.created_at = created_at
        self.updated_at = updated_at
        self.request_id = request_id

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
        if self.service is not None:
            result['service'] = self.service.to_dict()
        if self.status is not None:
            result['status'] = self.status.to_dict()
        if self.instances is not None:
            result['instances'] = [i.to_dict() for i in self.instances]
        if self.creator is not None:
            result['creator'] = self.creator
        if self.created_at is not None:
            result['createdAt'] = self.created_at
        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeServiceResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('service') is not None:
            self.service = ServiceConf().from_dict(m.get('service'))
        if m.get('status') is not None:
            self.status = ServiceStatus().from_dict(m.get('status'))
        if m.get('instances') is not None:
            self.instances = [InsInfo().from_dict(i) for i in m.get('instances')]
        if m.get('creator') is not None:
            self.creator = m.get('creator')
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')
        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self
