"""
Request entity for UpdateClusterCertRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_cce.models.configure_api_server_cert_san import ConfigureAPIServerCertSAN


class UpdateClusterCertRequest(AbstractModel):
    """
    Request entity for UpdateClusterCertRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, configure_api_server_cert_san):
        """
        Initialize UpdateClusterCertRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param configure_api_server_cert_san: configure_api_server_cert_san parameter
        :type configure_api_server_cert_san: ConfigureAPIServerCertSAN (required)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.configure_api_server_cert_san = configure_api_server_cert_san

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
        if self.configure_api_server_cert_san is not None:
            result['configureAPIServerCertSAN'] = self.configure_api_server_cert_san.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateClusterCertRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('configureAPIServerCertSAN') is not None:
            self.configure_api_server_cert_san = ConfigureAPIServerCertSAN().from_dict(
                m.get('configureAPIServerCertSAN')
            )
        return self
