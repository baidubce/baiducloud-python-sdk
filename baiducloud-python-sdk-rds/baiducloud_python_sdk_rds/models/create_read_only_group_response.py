"""
Request entity for CreateReadOnlyGroupResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_rds.models.dict import Dict


class CreateReadOnlyGroupResponse(BceResponse):
    """
    CreateReadOnlyGroupResponse
    """

    def __init__(
        self,
        ro_group_id=None,
        status=None,
        ro_group_name=None,
        source_app_id=None,
        app_amount=None,
        vpc_id=None,
        subnet_id=None,
        enable_delay_off=None,
        delay_threshold=None,
        least_app_amount=None,
        balance_reload=None,
        bgw_group_exclusive=None,
        bgw_group_id=None,
        endpoint=None,
    ):
        """
        Initialize CreateReadOnlyGroupResponse response.

        :param ro_group_id: 只读组ID
        :type ro_group_id: str (optional)

        :param status: 只读组状态：creating
        :type status: str (optional)

        :param ro_group_name: 只读组名称 。支持数字、大小写字母、中文以及英文下划线，字母开头且不超过32个字符
        :type ro_group_name: str (optional)

        :param source_app_id: 指定实例 ID
        :type source_app_id: str (optional)

        :param app_amount: 绑定资源数，创建时，默认为0
        :type app_amount: int (optional)

        :param vpc_id: VPC ID
        :type vpc_id: str (optional)

        :param subnet_id: 子网 ID
        :type subnet_id: str (optional)

        :param enable_delay_off: RequestBody参数
        :type enable_delay_off: bool (optional)

        :param delay_threshold: 延迟阈值，取值为大于等于0的整数。默认为10
        :type delay_threshold: int (optional)

        :param least_app_amount: 组内最少保留实例数目，取值为0~5之间的整数。默认为1
        :type least_app_amount: int (optional)

        :param balance_reload: 是否启用重新负载均衡开关，默认为关闭。启用后，组内只读实例发生权重修改时会断开老连接
        :type balance_reload: bool (optional)

        :param bgw_group_exclusive: 分配到共享集群还是专属集群，默认false
        :type bgw_group_exclusive: bool (optional)

        :param bgw_group_id: 否
        :type bgw_group_id: str (optional)

        :param endpoint: endpoint field
        :type endpoint: Dict (optional)
        """
        super().__init__()
        self.ro_group_id = ro_group_id
        self.status = status
        self.ro_group_name = ro_group_name
        self.source_app_id = source_app_id
        self.app_amount = app_amount
        self.vpc_id = vpc_id
        self.subnet_id = subnet_id
        self.enable_delay_off = enable_delay_off
        self.delay_threshold = delay_threshold
        self.least_app_amount = least_app_amount
        self.balance_reload = balance_reload
        self.bgw_group_exclusive = bgw_group_exclusive
        self.bgw_group_id = bgw_group_id
        self.endpoint = endpoint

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
        if self.ro_group_id is not None:
            result['roGroupId'] = self.ro_group_id
        if self.status is not None:
            result['status'] = self.status
        if self.ro_group_name is not None:
            result['roGroupName'] = self.ro_group_name
        if self.source_app_id is not None:
            result['sourceAppId'] = self.source_app_id
        if self.app_amount is not None:
            result['appAmount'] = self.app_amount
        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id
        if self.subnet_id is not None:
            result['subnetId'] = self.subnet_id
        if self.enable_delay_off is not None:
            result['enableDelayOff'] = self.enable_delay_off
        if self.delay_threshold is not None:
            result['delayThreshold'] = self.delay_threshold
        if self.least_app_amount is not None:
            result['leastAppAmount'] = self.least_app_amount
        if self.balance_reload is not None:
            result['balanceReload'] = self.balance_reload
        if self.bgw_group_exclusive is not None:
            result['bgwGroupExclusive'] = self.bgw_group_exclusive
        if self.bgw_group_id is not None:
            result['bgwGroupId'] = self.bgw_group_id
        if self.endpoint is not None:
            result['endpoint'] = self.endpoint.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateReadOnlyGroupResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('roGroupId') is not None:
            self.ro_group_id = m.get('roGroupId')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('roGroupName') is not None:
            self.ro_group_name = m.get('roGroupName')
        if m.get('sourceAppId') is not None:
            self.source_app_id = m.get('sourceAppId')
        if m.get('appAmount') is not None:
            self.app_amount = m.get('appAmount')
        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')
        if m.get('subnetId') is not None:
            self.subnet_id = m.get('subnetId')
        if m.get('enableDelayOff') is not None:
            self.enable_delay_off = m.get('enableDelayOff')
        if m.get('delayThreshold') is not None:
            self.delay_threshold = m.get('delayThreshold')
        if m.get('leastAppAmount') is not None:
            self.least_app_amount = m.get('leastAppAmount')
        if m.get('balanceReload') is not None:
            self.balance_reload = m.get('balanceReload')
        if m.get('bgwGroupExclusive') is not None:
            self.bgw_group_exclusive = m.get('bgwGroupExclusive')
        if m.get('bgwGroupId') is not None:
            self.bgw_group_id = m.get('bgwGroupId')
        if m.get('endpoint') is not None:
            self.endpoint = Dict().from_dict(m.get('endpoint'))
        return self
