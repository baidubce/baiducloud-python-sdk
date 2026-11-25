"""
RoGroup information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_rds.models.instance_dict import InstanceDict

from baiducloud_python_sdk_rds.models.app_list import AppList

from baiducloud_python_sdk_rds.models.simple_vpc_vo import SimpleVpcVo

from baiducloud_python_sdk_rds.models.subnet_vo import SubnetVo

from baiducloud_python_sdk_rds.models.simple_vpc_vo import SimpleVpcVo

from baiducloud_python_sdk_rds.models.dict import Dict

from baiducloud_python_sdk_rds.models.app_list import AppList


class RoGroup(AbstractModel):
    """
    RoGroup
    """

    def __init__(
        self,
        ro_group_id=None,
        ro_group_name=None,
        ro_group_endpoint=None,
        vpc_id=None,
        subnet_id=None,
        eip_status=None,
        ro_group_app_list=None,
        simple_vpc_vo=None,
        subnet_vo=None,
        vpc_vo=None,
        status=None,
        endpoint=None,
        source_app_id=None,
        instance_short_id=None,
        app_amount=None,
        app_list=None,
        enable_delay_off=None,
        delay_threshold=None,
        least_app_amount=None,
        balance_reload=None,
        bgw_group_exclusive=None,
        bgw_group_id=None,
        region=None,
    ):
        """
        Initialize RoGroup instance.

        :param ro_group_id: 只读组ID
        :type ro_group_id: str (optional)

        :param ro_group_name: 只读组名称
        :type ro_group_name: str (optional)

        :param ro_group_endpoint: ro_group_endpoint attribute
        :type ro_group_endpoint: InstanceDict (optional)

        :param vpc_id: VPC ID
        :type vpc_id: str (optional)

        :param subnet_id: 子网ID
        :type subnet_id: str (optional)

        :param eip_status: eip_status attribute
        :type eip_status: str (optional)

        :param ro_group_app_list: 只读组列表。
        :type ro_group_app_list: List[AppList] (optional)

        :param simple_vpc_vo: simple_vpc_vo attribute
        :type simple_vpc_vo: SimpleVpcVo (optional)

        :param subnet_vo: subnet_vo attribute
        :type subnet_vo: SubnetVo (optional)

        :param vpc_vo: vpc_vo attribute
        :type vpc_vo: SimpleVpcVo (optional)

        :param status: 只读组状态
        :type status: str (optional)

        :param endpoint: endpoint attribute
        :type endpoint: Dict (optional)

        :param source_app_id: 指定实例ID
        :type source_app_id: str (optional)

        :param instance_short_id: 实例短ID
        :type instance_short_id: str (optional)

        :param app_amount: 只读组绑定只读实例数量
        :type app_amount: int (optional)

        :param app_list: 只读组详情
        :type app_list: List[AppList] (optional)

        :param enable_delay_off: 是否启用延迟剔除。true：启用，false：未启用
        :type enable_delay_off: bool (optional)

        :param delay_threshold: 延迟阈值
        :type delay_threshold: int (optional)

        :param least_app_amount: 组内最少保留实例数目
        :type least_app_amount: int (optional)

        :param balance_reload: 是否启用重新负载均衡开关,true：启用，false：未启用。
        :type balance_reload: bool (optional)

        :param bgw_group_exclusive: 分配到共享集群还是专属集群,true：共享集群、false专属集群。
        :type bgw_group_exclusive: bool (optional)

        :param bgw_group_id: 集群ID
        :type bgw_group_id: str (optional)

        :param region: 地域。如：bj、cd
        :type region: str (optional)
        """
        super().__init__()
        self.ro_group_id = ro_group_id
        self.ro_group_name = ro_group_name
        self.ro_group_endpoint = ro_group_endpoint
        self.vpc_id = vpc_id
        self.subnet_id = subnet_id
        self.eip_status = eip_status
        self.ro_group_app_list = ro_group_app_list
        self.simple_vpc_vo = simple_vpc_vo
        self.subnet_vo = subnet_vo
        self.vpc_vo = vpc_vo
        self.status = status
        self.endpoint = endpoint
        self.source_app_id = source_app_id
        self.instance_short_id = instance_short_id
        self.app_amount = app_amount
        self.app_list = app_list
        self.enable_delay_off = enable_delay_off
        self.delay_threshold = delay_threshold
        self.least_app_amount = least_app_amount
        self.balance_reload = balance_reload
        self.bgw_group_exclusive = bgw_group_exclusive
        self.bgw_group_id = bgw_group_id
        self.region = region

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
        if self.ro_group_id is not None:
            result['roGroupId'] = self.ro_group_id
        if self.ro_group_name is not None:
            result['roGroupName'] = self.ro_group_name
        if self.ro_group_endpoint is not None:
            result['roGroupEndpoint'] = self.ro_group_endpoint.to_dict()
        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id
        if self.subnet_id is not None:
            result['subnetId'] = self.subnet_id
        if self.eip_status is not None:
            result['eipStatus'] = self.eip_status
        if self.ro_group_app_list is not None:
            result['roGroupAppList'] = [i.to_dict() for i in self.ro_group_app_list]
        if self.simple_vpc_vo is not None:
            result['SimpleVpcVo'] = self.simple_vpc_vo.to_dict()
        if self.subnet_vo is not None:
            result['subnetVo'] = self.subnet_vo.to_dict()
        if self.vpc_vo is not None:
            result['vpcVo'] = self.vpc_vo.to_dict()
        if self.status is not None:
            result['status'] = self.status
        if self.endpoint is not None:
            result['endpoint'] = self.endpoint.to_dict()
        if self.source_app_id is not None:
            result['sourceAppId'] = self.source_app_id
        if self.instance_short_id is not None:
            result['instanceShortId'] = self.instance_short_id
        if self.app_amount is not None:
            result['appAmount'] = self.app_amount
        if self.app_list is not None:
            result['appList'] = [i.to_dict() for i in self.app_list]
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
        if self.region is not None:
            result['region'] = self.region
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: RoGroup

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('roGroupId') is not None:
            self.ro_group_id = m.get('roGroupId')
        if m.get('roGroupName') is not None:
            self.ro_group_name = m.get('roGroupName')
        if m.get('roGroupEndpoint') is not None:
            self.ro_group_endpoint = InstanceDict().from_dict(m.get('roGroupEndpoint'))
        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')
        if m.get('subnetId') is not None:
            self.subnet_id = m.get('subnetId')
        if m.get('eipStatus') is not None:
            self.eip_status = m.get('eipStatus')
        if m.get('roGroupAppList') is not None:
            self.ro_group_app_list = [AppList().from_dict(i) for i in m.get('roGroupAppList')]
        if m.get('SimpleVpcVo') is not None:
            self.simple_vpc_vo = SimpleVpcVo().from_dict(m.get('SimpleVpcVo'))
        if m.get('subnetVo') is not None:
            self.subnet_vo = SubnetVo().from_dict(m.get('subnetVo'))
        if m.get('vpcVo') is not None:
            self.vpc_vo = SimpleVpcVo().from_dict(m.get('vpcVo'))
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('endpoint') is not None:
            self.endpoint = Dict().from_dict(m.get('endpoint'))
        if m.get('sourceAppId') is not None:
            self.source_app_id = m.get('sourceAppId')
        if m.get('instanceShortId') is not None:
            self.instance_short_id = m.get('instanceShortId')
        if m.get('appAmount') is not None:
            self.app_amount = m.get('appAmount')
        if m.get('appList') is not None:
            self.app_list = [AppList().from_dict(i) for i in m.get('appList')]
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
        if m.get('region') is not None:
            self.region = m.get('region')
        return self
