"""
Request entity for UpdateSecurityGroupsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateSecurityGroupsRequest(AbstractModel):
    """
    Request entity for UpdateSecurityGroupsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, security_group_ids):
        """
        Initialize UpdateSecurityGroupsRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param security_group_ids: security_group_ids parameter
        :type security_group_ids: List[str] (required)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.security_group_ids = security_group_ids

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
        if self.security_group_ids is not None:
            result['securityGroupIds'] = self.security_group_ids
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateSecurityGroupsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterId') is not None:
            self.cluster_id = m.get('clusterId')
        if m.get('securityGroupIds') is not None:
            self.security_group_ids = m.get('securityGroupIds')
        return self
