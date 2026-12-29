"""
Response model for GetAdminKubeconfigResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class GetAdminKubeconfigResponse(BceResponse):
    """
    GetAdminKubeconfigResponse
    """

    def __init__(self, kube_config=None, kube_config_type=None, request_id=None):
        """
        Initialize GetAdminKubeconfigResponse response.

        :param kube_config: kubeconfig 内容
        :type kube_config: str (optional)

        :param kube_config_type: kube_config_type field
        :type kube_config_type: str (optional)

        :param request_id: 请求 ID，问题定位提供该 ID
        :type request_id: str (optional)
        """
        super().__init__()
        self.kube_config = kube_config
        self.kube_config_type = kube_config_type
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
        if self.kube_config is not None:
            result['kubeConfig'] = self.kube_config
        if self.kube_config_type is not None:
            result['kubeConfigType'] = self.kube_config_type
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
        :rtype: GetAdminKubeconfigResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('kubeConfig') is not None:
            self.kube_config = m.get('kubeConfig')
        if m.get('kubeConfigType') is not None:
            self.kube_config_type = m.get('kubeConfigType')
        if m.get('requestID') is not None:
            self.request_id = m.get('requestID')
        return self
