"""
Request entity for CreateReadOnlyGroupRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateReadOnlyGroupRequest(AbstractModel):
    """
    Request entity for CreateReadOnlyGroupRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        source_app_id,
        vpc_id,
        subnet_id,
        ro_group_name=None,
        enable_delay_off=None,
        least_app_amount=None,
        balance_reload=None,
        bgw_group_exclusive=None,
        bgw_group_id=None,
        entry_port=None,
        vnet_ip=None,
        delay_threshold=None,
    ):
        """
        Initialize CreateReadOnlyGroupRequest request entity.

        :param source_app_id: source_app_id parameter
        :type source_app_id: str (required)

        :param vpc_id: VPC ID
        :type vpc_id: str (required)

        :param subnet_id: 子网 ID
        :type subnet_id: str (required)

        :param ro_group_name: 只读组名称
        :type ro_group_name: str (optional)

        :param enable_delay_off: 是否启用延迟剔除，默认为关闭。启用后，组内的只读实例一旦发生延迟且达到阈值后，在满足最少实例保留数目条件下会将其剔除出组
        :type enable_delay_off: bool (optional)

        :param least_app_amount: 组内最少保留实例数目，取值为0~5之间的整数。默认为1
        :type least_app_amount: int (optional)

        :param balance_reload: 是否启用重新负载均衡开关，默认为关闭。启用后，组内只读实例发生权重修改时会断开老连接
        :type balance_reload: bool (optional)

        :param bgw_group_exclusive: 分配到共享集群还是专属集群，默认false
        :type bgw_group_exclusive: bool (optional)

        :param bgw_group_id: bgw_group_id parameter
        :type bgw_group_id: str (optional)

        :param entry_port: 服务端口，MySQL默认为3306
        :type entry_port: int (optional)

        :param vnet_ip: 内网IP
        :type vnet_ip: str (optional)

        :param delay_threshold: 延迟阈值，取值为大于等于0的整数。默认为10
        :type delay_threshold: int (optional)
        """
        super().__init__()
        self.source_app_id = source_app_id
        self.vpc_id = vpc_id
        self.subnet_id = subnet_id
        self.ro_group_name = ro_group_name
        self.enable_delay_off = enable_delay_off
        self.least_app_amount = least_app_amount
        self.balance_reload = balance_reload
        self.bgw_group_exclusive = bgw_group_exclusive
        self.bgw_group_id = bgw_group_id
        self.entry_port = entry_port
        self.vnet_ip = vnet_ip
        self.delay_threshold = delay_threshold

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
        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id
        if self.subnet_id is not None:
            result['subnetId'] = self.subnet_id
        if self.ro_group_name is not None:
            result['roGroupName'] = self.ro_group_name
        if self.enable_delay_off is not None:
            result['enableDelayOff'] = self.enable_delay_off
        if self.least_app_amount is not None:
            result['leastAppAmount'] = self.least_app_amount
        if self.balance_reload is not None:
            result['balanceReload'] = self.balance_reload
        if self.bgw_group_exclusive is not None:
            result['bgwGroupExclusive'] = self.bgw_group_exclusive
        if self.bgw_group_id is not None:
            result['bgwGroupId'] = self.bgw_group_id
        if self.entry_port is not None:
            result['entryPort'] = self.entry_port
        if self.vnet_ip is not None:
            result['vnetIp'] = self.vnet_ip
        if self.delay_threshold is not None:
            result['delayThreshold'] = self.delay_threshold
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateReadOnlyGroupRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sourceAppId') is not None:
            self.source_app_id = m.get('sourceAppId')
        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')
        if m.get('subnetId') is not None:
            self.subnet_id = m.get('subnetId')
        if m.get('roGroupName') is not None:
            self.ro_group_name = m.get('roGroupName')
        if m.get('enableDelayOff') is not None:
            self.enable_delay_off = m.get('enableDelayOff')
        if m.get('leastAppAmount') is not None:
            self.least_app_amount = m.get('leastAppAmount')
        if m.get('balanceReload') is not None:
            self.balance_reload = m.get('balanceReload')
        if m.get('bgwGroupExclusive') is not None:
            self.bgw_group_exclusive = m.get('bgwGroupExclusive')
        if m.get('bgwGroupId') is not None:
            self.bgw_group_id = m.get('bgwGroupId')
        if m.get('entryPort') is not None:
            self.entry_port = m.get('entryPort')
        if m.get('vnetIp') is not None:
            self.vnet_ip = m.get('vnetIp')
        if m.get('delayThreshold') is not None:
            self.delay_threshold = m.get('delayThreshold')
        return self
