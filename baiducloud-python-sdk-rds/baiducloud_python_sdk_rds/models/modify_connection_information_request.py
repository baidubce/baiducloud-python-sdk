"""
Request entity for ModifyConnectionInformationRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_rds.models.instance_dict import InstanceDict


class ModifyConnectionInformationRequest(AbstractModel):
    """
    Request entity for ModifyConnectionInformationRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        source_app_id,
        ro_group_id,
        endpoint,
        address,
        ro_group_name=None,
        least_app_amount=None,
        delay_threshold=None,
        port=None,
        vnet_ip=None,
        inet_ip=None,
    ):
        """
        Initialize ModifyConnectionInformationRequest request entity.

        :param source_app_id: source_app_id parameter
        :type source_app_id: str (required)

        :param ro_group_id: ro_group_id parameter
        :type ro_group_id: str (required)

        :param ro_group_name: 只读组名称
        :type ro_group_name: str (optional)

        :param endpoint: endpoint parameter
        :type endpoint: InstanceDict (required)

        :param least_app_amount: 组内最少保留实例数目，取值为0~5之间的整数。默认为1
        :type least_app_amount: int (optional)

        :param delay_threshold: 延迟阈值，取值为大于等于0的整数。默认为10
        :type delay_threshold: int (optional)

        :param port: 端口范围：1024 - 65535
        :type port: int (optional)

        :param vnet_ip: 内网IP
        :type vnet_ip: str (optional)

        :param inet_ip: 外网IP
        :type inet_ip: str (optional)

        :param address: address由小写字母、数字或者-组成， 以小写字母开头，长度在3-30之间；不包含后缀
        :type address: str (required)
        """
        super().__init__()
        self.source_app_id = source_app_id
        self.ro_group_id = ro_group_id
        self.ro_group_name = ro_group_name
        self.endpoint = endpoint
        self.least_app_amount = least_app_amount
        self.delay_threshold = delay_threshold
        self.port = port
        self.vnet_ip = vnet_ip
        self.inet_ip = inet_ip
        self.address = address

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
        if self.ro_group_name is not None:
            result['roGroupName'] = self.ro_group_name
        if self.endpoint is not None:
            result['endpoint'] = self.endpoint.to_dict()
        if self.least_app_amount is not None:
            result['leastAppAmount'] = self.least_app_amount
        if self.delay_threshold is not None:
            result['delayThreshold'] = self.delay_threshold
        if self.port is not None:
            result['port'] = self.port
        if self.vnet_ip is not None:
            result['vnetIp'] = self.vnet_ip
        if self.inet_ip is not None:
            result['inetIp'] = self.inet_ip
        if self.address is not None:
            result['address'] = self.address
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ModifyConnectionInformationRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sourceAppId') is not None:
            self.source_app_id = m.get('sourceAppId')
        if m.get('roGroupId') is not None:
            self.ro_group_id = m.get('roGroupId')
        if m.get('roGroupName') is not None:
            self.ro_group_name = m.get('roGroupName')
        if m.get('endpoint') is not None:
            self.endpoint = InstanceDict().from_dict(m.get('endpoint'))
        if m.get('leastAppAmount') is not None:
            self.least_app_amount = m.get('leastAppAmount')
        if m.get('delayThreshold') is not None:
            self.delay_threshold = m.get('delayThreshold')
        if m.get('port') is not None:
            self.port = m.get('port')
        if m.get('vnetIp') is not None:
            self.vnet_ip = m.get('vnetIp')
        if m.get('inetIp') is not None:
            self.inet_ip = m.get('inetIp')
        if m.get('address') is not None:
            self.address = m.get('address')
        return self
