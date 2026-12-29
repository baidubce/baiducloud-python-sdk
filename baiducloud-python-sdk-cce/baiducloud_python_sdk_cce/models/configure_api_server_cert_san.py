"""
ConfigureAPIServerCertSAN information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ConfigureAPIServerCertSAN(AbstractModel):
    """
    ConfigureAPIServerCertSAN
    """

    def __init__(self, cluster_id=None, api_server_cert_san=None):
        """
        Initialize ConfigureAPIServerCertSAN instance.

        :param cluster_id: 集群 ID（需与 URL 参数中的 clusterID 一致）
        :type cluster_id: str (optional)

        :param api_server_cert_san: 新的证书 SAN 列表，支持域名或 IP 地址格式
        :type api_server_cert_san: List[str] (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.api_server_cert_san = api_server_cert_san

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.cluster_id is not None:
            result['clusterID'] = self.cluster_id
        if self.api_server_cert_san is not None:
            result['apiServerCertSAN'] = self.api_server_cert_san
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ConfigureAPIServerCertSAN

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('apiServerCertSAN') is not None:
            self.api_server_cert_san = m.get('apiServerCertSAN')
        return self
