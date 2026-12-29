"""
Request entity for GetComponentStatusV2Request information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class GetComponentStatusV2Request(AbstractModel):
    """
    Request entity for GetComponentStatusV2Request operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, addons=None):
        """
        Initialize GetComponentStatusV2Request request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param addons: addons parameter
        :type addons: str (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.addons = addons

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
        :rtype: GetComponentStatusV2Request

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('addons') is not None:
            self.addons = m.get('addons')
        return self
