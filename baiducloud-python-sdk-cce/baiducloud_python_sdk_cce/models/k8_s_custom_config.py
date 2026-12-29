"""
K8SCustomConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class K8SCustomConfig(AbstractModel):
    """
    K8SCustomConfig
    """

    def __init__(self, kube_apiqps=None, kube_api_burst=None):
        """
        Initialize K8SCustomConfig instance.

        :param kube_apiqps: 与 Kubernetes API 服务器通信时的 QPS 限制
        :type kube_apiqps: int (optional)

        :param kube_api_burst: 与 Kubernetes API 服务器通信时突发的流量限制
        :type kube_api_burst: int (optional)
        """
        super().__init__()
        self.kube_apiqps = kube_apiqps
        self.kube_api_burst = kube_api_burst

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
        if self.kube_apiqps is not None:
            result['kubeAPIQPS'] = self.kube_apiqps
        if self.kube_api_burst is not None:
            result['kubeAPIBurst'] = self.kube_api_burst
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: K8SCustomConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('kubeAPIQPS') is not None:
            self.kube_apiqps = m.get('kubeAPIQPS')
        if m.get('kubeAPIBurst') is not None:
            self.kube_api_burst = m.get('kubeAPIBurst')
        return self
