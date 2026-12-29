"""
Request entity for GetAdminKubeconfigRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class GetAdminKubeconfigRequest(AbstractModel):
    """
    Request entity for GetAdminKubeconfigRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, type):
        """
        Initialize GetAdminKubeconfigRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param type: type parameter
        :type type: str (required)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.type = type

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetAdminKubeconfigRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('type') is not None:
            self.type = m.get('type')
        return self
