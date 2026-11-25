"""
Request entity for ReadOnlyInstanceAddedToReadOnlyGroupRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_rds.models.app_list import AppList


class ReadOnlyInstanceAddedToReadOnlyGroupRequest(AbstractModel):
    """
    Request entity for ReadOnlyInstanceAddedToReadOnlyGroupRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, source_app_id, ro_group_id, read_replica_list):
        """
        Initialize ReadOnlyInstanceAddedToReadOnlyGroupRequest request entity.

        :param source_app_id: source_app_id parameter
        :type source_app_id: str (required)

        :param ro_group_id: ro_group_id parameter
        :type ro_group_id: str (required)

        :param read_replica_list: read_replica_list parameter
        :type read_replica_list: List[AppList] (required)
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
            result['readReplicaList'] = [i.to_dict() for i in self.read_replica_list]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ReadOnlyInstanceAddedToReadOnlyGroupRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sourceAppId') is not None:
            self.source_app_id = m.get('sourceAppId')
        if m.get('roGroupId') is not None:
            self.ro_group_id = m.get('roGroupId')
        if m.get('readReplicaList') is not None:
            self.read_replica_list = [AppList().from_dict(i) for i in m.get('readReplicaList')]
        return self
