"""
Request entity for ReadOnlyInstanceLeavesReadOnlyGroupRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ReadOnlyInstanceLeavesReadOnlyGroupRequest(AbstractModel):
    """
    Request entity for ReadOnlyInstanceLeavesReadOnlyGroupRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, source_app_id, ro_group_id, read_replica_list):
        """
        Initialize ReadOnlyInstanceLeavesReadOnlyGroupRequest request entity.

        :param source_app_id: source_app_id parameter
        :type source_app_id: str (required)

        :param ro_group_id: ro_group_id parameter
        :type ro_group_id: str (required)

        :param read_replica_list: 要离开的只读实例ID列表 ,多个逗号分隔
        :type read_replica_list: List[str] (required)
        """
        super().__init__()
        self.source_app_id = source_app_id
        self.ro_group_id = ro_group_id
        self.read_replica_list = read_replica_list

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
        if self.read_replica_list is not None:
            result['readReplicaList'] = self.read_replica_list
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ReadOnlyInstanceLeavesReadOnlyGroupRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sourceAppId') is not None:
            self.source_app_id = m.get('sourceAppId')
        if m.get('roGroupId') is not None:
            self.ro_group_id = m.get('roGroupId')
        if m.get('readReplicaList') is not None:
            self.read_replica_list = m.get('readReplicaList')
        return self
