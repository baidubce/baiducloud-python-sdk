"""
Request entity for AddReadOnlyNodesToReplicaSetInstancesResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class AddReadOnlyNodesToReplicaSetInstancesResponse(BceResponse):
    """
    AddReadOnlyNodesToReplicaSetInstancesResponse
    """

    def __init__(self, order_id=None, readonly_member_ids=None):
        """
        Initialize AddReadOnlyNodesToReplicaSetInstancesResponse response.

        :param order_id: 添加只读节点的订单号
        :type order_id: str (optional)

        :param readonly_member_ids: 添加的只读节点的ID列表
        :type readonly_member_ids: List[str] (optional)
        """
        super().__init__()
        self.order_id = order_id
        self.readonly_member_ids = readonly_member_ids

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
        if self.order_id is not None:
            result['orderId'] = self.order_id
        if self.readonly_member_ids is not None:
            result['readonlyMemberIds'] = self.readonly_member_ids
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AddReadOnlyNodesToReplicaSetInstancesResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('orderId') is not None:
            self.order_id = m.get('orderId')
        if m.get('readonlyMemberIds') is not None:
            self.readonly_member_ids = m.get('readonlyMemberIds')
        return self
