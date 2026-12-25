"""
Response model for CheckContainerNetworkCIDRResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cce.models.cluster_ipcidr_conflict import ClusterIPCIDRConflict
from baiducloud_python_sdk_cce.models.container_cidr_conflict import ContainerCIDRConflict


class CheckContainerNetworkCIDRResponse(BceResponse):
    """
    CheckContainerNetworkCIDRResponse
    """

    def __init__(
        self,
        cluster_ipcidr_conflict=None,
        container_cidr_conflict=None,
        err_msg=None,
        is_conflict=None,
        max_node_num=None,
        request_id=None,
    ):
        """
        Initialize CheckContainerNetworkCIDRResponse response.

        :param cluster_ipcidr_conflict: cluster_ipcidr_conflict field
        :type cluster_ipcidr_conflict: ClusterIPCIDRConflict (optional)

        :param container_cidr_conflict: container_cidr_conflict field
        :type container_cidr_conflict: ContainerCIDRConflict (optional)

        :param err_msg: 错误信息。
        :type err_msg: str (optional)

        :param is_conflict: 是否存在网段冲突。
        :type is_conflict: bool (optional)

        :param max_node_num: 最大节点数量。
        :type max_node_num: int (optional)

        :param request_id: 请求 ID，用于问题定位。
        :type request_id: str (optional)
        """
        super().__init__()
        self.cluster_ipcidr_conflict = cluster_ipcidr_conflict
        self.container_cidr_conflict = container_cidr_conflict
        self.err_msg = err_msg
        self.is_conflict = is_conflict
        self.max_node_num = max_node_num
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
        if self.cluster_ipcidr_conflict is not None:
            result['clusterIPCIDRConflict'] = self.cluster_ipcidr_conflict.to_dict()
        if self.container_cidr_conflict is not None:
            result['containerCIDRConflict'] = self.container_cidr_conflict.to_dict()
        if self.err_msg is not None:
            result['errMsg'] = self.err_msg
        if self.is_conflict is not None:
            result['isConflict'] = self.is_conflict
        if self.max_node_num is not None:
            result['maxNodeNum'] = self.max_node_num
        if self.request_id is not None:
            result['requestID'] = self.request_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CheckContainerNetworkCIDRResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterIPCIDRConflict') is not None:
            self.cluster_ipcidr_conflict = ClusterIPCIDRConflict().from_dict(m.get('clusterIPCIDRConflict'))
        if m.get('containerCIDRConflict') is not None:
            self.container_cidr_conflict = ContainerCIDRConflict().from_dict(m.get('containerCIDRConflict'))
        if m.get('errMsg') is not None:
            self.err_msg = m.get('errMsg')
        if m.get('isConflict') is not None:
            self.is_conflict = m.get('isConflict')
        if m.get('maxNodeNum') is not None:
            self.max_node_num = m.get('maxNodeNum')
        if m.get('requestID') is not None:
            self.request_id = m.get('requestID')
        return self
