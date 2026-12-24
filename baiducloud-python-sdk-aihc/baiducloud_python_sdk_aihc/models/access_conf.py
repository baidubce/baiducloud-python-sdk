"""
AccessConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.ai_gateway_conf import AiGatewayConf


class AccessConf(AbstractModel):
    """
    AccessConf
    """

    def __init__(
        self,
        public_access=None,
        eip=None,
        ai_gateway=None,
        network_type=None,
        blb_id=None,
        service_labels=None,
        service_annotations=None,
    ):
        """
        Initialize AccessConf instance.

        :param public_access: 选填。是否开启公网访问，不填默认false
        :type public_access: bool (optional)

        :param eip: 选填。开启公网时且networkType为空时必填，选用的EIP IP地址
        :type eip: str (optional)

        :param ai_gateway: ai_gateway attribute
        :type ai_gateway: AiGatewayConf (optional)

        :param network_type: 选填。网络类型： 空 或者 aiGateway
        :type network_type: str (optional)

        :param blb_id: 选填。blb id，networkType设置为\"\"时，blb id须设置
        :type blb_id: str (optional)

        :param service_labels: 选填。kubernetes service labels
        :type service_labels: Dict[str, str] (optional)

        :param service_annotations: 选填。kubernetes service annotations
        :type service_annotations: Dict[str, str] (optional)
        """
        super().__init__()
        self.public_access = public_access
        self.eip = eip
        self.ai_gateway = ai_gateway
        self.network_type = network_type
        self.blb_id = blb_id
        self.service_labels = service_labels
        self.service_annotations = service_annotations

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
        if self.public_access is not None:
            result['publicAccess'] = self.public_access
        if self.eip is not None:
            result['eip'] = self.eip
        if self.ai_gateway is not None:
            result['aiGateway'] = self.ai_gateway.to_dict()
        if self.network_type is not None:
            result['networkType'] = self.network_type
        if self.blb_id is not None:
            result['blbId'] = self.blb_id
        if self.service_labels is not None:
            result['serviceLabels'] = self.service_labels
        if self.service_annotations is not None:
            result['serviceAnnotations'] = self.service_annotations
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AccessConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('publicAccess') is not None:
            self.public_access = m.get('publicAccess')
        if m.get('eip') is not None:
            self.eip = m.get('eip')
        if m.get('aiGateway') is not None:
            self.ai_gateway = AiGatewayConf().from_dict(m.get('aiGateway'))
        if m.get('networkType') is not None:
            self.network_type = m.get('networkType')
        if m.get('blbId') is not None:
            self.blb_id = m.get('blbId')
        if m.get('serviceLabels') is not None:
            self.service_labels = m.get('serviceLabels')
        if m.get('serviceAnnotations') is not None:
            self.service_annotations = m.get('serviceAnnotations')
        return self
