"""
InstanceSpec information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.existed_option import ExistedOption

from baiducloud_python_sdk_cce.models.bbc_option import BBCOption

from baiducloud_python_sdk_cce.models.hpas_option import HPASOption

from baiducloud_python_sdk_cce.models.bec_option import BECOption

from baiducloud_python_sdk_cce.models.ai_infra_option import AIInfraOption

from baiducloud_python_sdk_cce.models.ultra_server_option import UltraServerOption

from baiducloud_python_sdk_cce.models.vpc_config import VPCConfig

from baiducloud_python_sdk_cce.models.instance_resource import InstanceResource

from baiducloud_python_sdk_cce.models.instance_os import InstanceOS

from baiducloud_python_sdk_cce.models.eip_option import EIPOption

from baiducloud_python_sdk_cce.models.instance_pre_charging_option import InstancePreChargingOption

from baiducloud_python_sdk_cce.models.delete_option import DeleteOption

from baiducloud_python_sdk_cce.models.deploy_custom_config import DeployCustomConfig

from baiducloud_python_sdk_cce.models.tag import Tag

from baiducloud_python_sdk_cce.models.taint import Taint

from baiducloud_python_sdk_cce.models.bid_option import BidOption

from baiducloud_python_sdk_cce.models.iam_role import IAMRole


class InstanceSpec(AbstractModel):
    """
    InstanceSpec
    """

    def __init__(
        self,
        cce_instance_id=None,
        instance_name=None,
        runtime_type=None,
        runtime_version=None,
        cluster_id=None,
        cluster_role=None,
        instance_group_id=None,
        instance_group_name=None,
        master_type=None,
        existed=None,
        existed_option=None,
        machine_type=None,
        instance_type=None,
        deploy_set_id=None,
        deploy_set_ids=None,
        auto_snapshot_id=None,
        bbc_option=None,
        hpas_option=None,
        bec_option=None,
        ai_infra_option=None,
        ultra_server_option=None,
        vpc_config=None,
        instance_resource=None,
        image_id=None,
        instance_os=None,
        need_eip=None,
        relation_tag=None,
        user_data=None,
        eip_option=None,
        admin_password=None,
        ssh_key_id=None,
        instance_charging_type=None,
        instance_pre_charging_option=None,
        delete_option=None,
        deploy_custom_config=None,
        tags=None,
        labels=None,
        taints=None,
        annotations=None,
        bid=None,
        bid_option=None,
        is_open_hostname_domain=None,
        ehc_cluster_id=None,
        iam_role=None,
        kata_type=None,
        kata_version=None,
        check_gpu_driver=None,
        nvidia_container_toolkit_version=None,
        xpu_container_toolkit_version=None,
        scale_down_disabled=None,
    ):
        """
        Initialize InstanceSpec instance.

        :param cce_instance_id: 用于 CCE 唯一标识 Instance 如果用户不指定: CCE 默认生成；如果用户指定: CCE 按照规则生成
        :type cce_instance_id: str (optional)

        :param instance_name: 节点名称
        :type instance_name: str (optional)

        :param runtime_type: runtime_type attribute
        :type runtime_type: str (optional)

        :param runtime_version: 容器运行时的版本，默认推荐次新版本
        :type runtime_version: str (optional)

        :param cluster_id: 集群 ID. 在创建集群时无需填写
        :type cluster_id: str (optional)

        :param cluster_role: 节点在集群中的角色，可选 [ master, node ]. 创建集群时无需填写.
        :type cluster_role: str (optional)

        :param instance_group_id: 节点所属节点组 ID
        :type instance_group_id: str (optional)

        :param instance_group_name: 节点所属节点组名称
        :type instance_group_name: str (optional)

        :param master_type: master_type attribute
        :type master_type: str (optional)

        :param existed: 是否为已有节点. 仅在节点类型为已有节点时需要设置
        :type existed: bool (optional)

        :param existed_option: existed_option attribute
        :type existed_option: ExistedOption (optional)

        :param machine_type: machine_type attribute
        :type machine_type: str (optional)

        :param instance_type: instance_type attribute
        :type instance_type: str (optional)

        :param deploy_set_id: 部署集 ID
        :type deploy_set_id: str (optional)

        :param deploy_set_ids: 多部署集 ID 列表
        :type deploy_set_ids: List[str] (optional)

        :param auto_snapshot_id: 自动快照策略ID
        :type auto_snapshot_id: str (optional)

        :param bbc_option: bbc_option attribute
        :type bbc_option: BBCOption (optional)

        :param hpas_option: hpas_option attribute
        :type hpas_option: HPASOption (optional)

        :param bec_option: bec_option attribute
        :type bec_option: BECOption (optional)

        :param ai_infra_option: ai_infra_option attribute
        :type ai_infra_option: AIInfraOption (optional)

        :param ultra_server_option: ultra_server_option attribute
        :type ultra_server_option: UltraServerOption (optional)

        :param vpc_config: vpc_config attribute
        :type vpc_config: VPCConfig (optional)

        :param instance_resource: instance_resource attribute
        :type instance_resource: InstanceResource (optional)

        :param image_id: image_id attribute
        :type image_id: str (optional)

        :param instance_os: instance_os attribute
        :type instance_os: InstanceOS (optional)

        :param need_eip: 机器是否需要EIP
        :type need_eip: bool (optional)

        :param relation_tag: 是否将该节点上的tag应用到与该节点绑定的其他资源上，例如cds盘，默认为false
        :type relation_tag: bool (optional)

        :param user_data: user_data attribute
        :type user_data: str (optional)

        :param eip_option: eip_option attribute
        :type eip_option: EIPOption (optional)

        :param admin_password: admin_password attribute
        :type admin_password: str (optional)

        :param ssh_key_id: SSH Key ID
        :type ssh_key_id: str (optional)

        :param instance_charging_type: instance_charging_type attribute
        :type instance_charging_type: str (optional)

        :param instance_pre_charging_option: instance_pre_charging_option attribute
        :type instance_pre_charging_option: InstancePreChargingOption (optional)

        :param delete_option: delete_option attribute
        :type delete_option: DeleteOption (optional)

        :param deploy_custom_config: deploy_custom_config attribute
        :type deploy_custom_config: DeployCustomConfig (optional)

        :param tags: 节点 Tag 列表.
        :type tags: List[Tag] (optional)

        :param labels: 节点 Label 列表. 后台会节点自动添加cluster-id和cluster-role两个label
        :type labels: Dict[str, str] (optional)

        :param taints: 节点 Taint 列表
        :type taints: List[Taint] (optional)

        :param annotations: 节点 annotations 列表
        :type annotations: Dict[str, str] (optional)

        :param bid: 是否开启竞价，默认为 false
        :type bid: bool (optional)

        :param bid_option: bid_option attribute
        :type bid_option: BidOption (optional)

        :param is_open_hostname_domain: 是否自动生成hostname domain
        :type is_open_hostname_domain: bool (optional)

        :param ehc_cluster_id: ehc集群ID
        :type ehc_cluster_id: str (optional)

        :param iam_role: iam_role attribute
        :type iam_role: IAMRole (optional)

        :param kata_type: Kata 容器类型
        :type kata_type: str (optional)

        :param kata_version: Kata 容器版本
        :type kata_version: str (optional)

        :param check_gpu_driver: 是否开启 GPU 驱动检查
        :type check_gpu_driver: bool (optional)

        :param nvidia_container_toolkit_version: NVIDIA Container Toolkit 组件版本
        :type nvidia_container_toolkit_version: str (optional)

        :param xpu_container_toolkit_version: XPU Container Toolkit 组件版本
        :type xpu_container_toolkit_version: str (optional)

        :param scale_down_disabled: 节点缩容保护。设为 true 时在自动伸缩过程中被跳过
        :type scale_down_disabled: bool (optional)
        """
        super().__init__()
        self.cce_instance_id = cce_instance_id
        self.instance_name = instance_name
        self.runtime_type = runtime_type
        self.runtime_version = runtime_version
        self.cluster_id = cluster_id
        self.cluster_role = cluster_role
        self.instance_group_id = instance_group_id
        self.instance_group_name = instance_group_name
        self.master_type = master_type
        self.existed = existed
        self.existed_option = existed_option
        self.machine_type = machine_type
        self.instance_type = instance_type
        self.deploy_set_id = deploy_set_id
        self.deploy_set_ids = deploy_set_ids
        self.auto_snapshot_id = auto_snapshot_id
        self.bbc_option = bbc_option
        self.hpas_option = hpas_option
        self.bec_option = bec_option
        self.ai_infra_option = ai_infra_option
        self.ultra_server_option = ultra_server_option
        self.vpc_config = vpc_config
        self.instance_resource = instance_resource
        self.image_id = image_id
        self.instance_os = instance_os
        self.need_eip = need_eip
        self.relation_tag = relation_tag
        self.user_data = user_data
        self.eip_option = eip_option
        self.admin_password = admin_password
        self.ssh_key_id = ssh_key_id
        self.instance_charging_type = instance_charging_type
        self.instance_pre_charging_option = instance_pre_charging_option
        self.delete_option = delete_option
        self.deploy_custom_config = deploy_custom_config
        self.tags = tags
        self.labels = labels
        self.taints = taints
        self.annotations = annotations
        self.bid = bid
        self.bid_option = bid_option
        self.is_open_hostname_domain = is_open_hostname_domain
        self.ehc_cluster_id = ehc_cluster_id
        self.iam_role = iam_role
        self.kata_type = kata_type
        self.kata_version = kata_version
        self.check_gpu_driver = check_gpu_driver
        self.nvidia_container_toolkit_version = nvidia_container_toolkit_version
        self.xpu_container_toolkit_version = xpu_container_toolkit_version
        self.scale_down_disabled = scale_down_disabled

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
        if self.cce_instance_id is not None:
            result['cceInstanceID'] = self.cce_instance_id
        if self.instance_name is not None:
            result['instanceName'] = self.instance_name
        if self.runtime_type is not None:
            result['runtimeType'] = self.runtime_type
        if self.runtime_version is not None:
            result['runtimeVersion'] = self.runtime_version
        if self.cluster_id is not None:
            result['clusterID'] = self.cluster_id
        if self.cluster_role is not None:
            result['clusterRole'] = self.cluster_role
        if self.instance_group_id is not None:
            result['instanceGroupID'] = self.instance_group_id
        if self.instance_group_name is not None:
            result['instanceGroupName'] = self.instance_group_name
        if self.master_type is not None:
            result['masterType'] = self.master_type
        if self.existed is not None:
            result['existed'] = self.existed
        if self.existed_option is not None:
            result['existedOption'] = self.existed_option.to_dict()
        if self.machine_type is not None:
            result['machineType'] = self.machine_type
        if self.instance_type is not None:
            result['instanceType'] = self.instance_type
        if self.deploy_set_id is not None:
            result['deploySetID'] = self.deploy_set_id
        if self.deploy_set_ids is not None:
            result['deploySetIDs'] = self.deploy_set_ids
        if self.auto_snapshot_id is not None:
            result['autoSnapshotID'] = self.auto_snapshot_id
        if self.bbc_option is not None:
            result['bbcOption'] = self.bbc_option.to_dict()
        if self.hpas_option is not None:
            result['hpasOption'] = self.hpas_option.to_dict()
        if self.bec_option is not None:
            result['becOption'] = self.bec_option.to_dict()
        if self.ai_infra_option is not None:
            result['aiInfraOption'] = self.ai_infra_option.to_dict()
        if self.ultra_server_option is not None:
            result['ultraServerOption'] = self.ultra_server_option.to_dict()
        if self.vpc_config is not None:
            result['vpcConfig'] = self.vpc_config.to_dict()
        if self.instance_resource is not None:
            result['instanceResource'] = self.instance_resource.to_dict()
        if self.image_id is not None:
            result['imageID'] = self.image_id
        if self.instance_os is not None:
            result['instanceOS'] = self.instance_os.to_dict()
        if self.need_eip is not None:
            result['needEIP'] = self.need_eip
        if self.relation_tag is not None:
            result['relationTag'] = self.relation_tag
        if self.user_data is not None:
            result['userData'] = self.user_data
        if self.eip_option is not None:
            result['eipOption'] = self.eip_option.to_dict()
        if self.admin_password is not None:
            result['adminPassword'] = self.admin_password
        if self.ssh_key_id is not None:
            result['sshKeyID'] = self.ssh_key_id
        if self.instance_charging_type is not None:
            result['instanceChargingType'] = self.instance_charging_type
        if self.instance_pre_charging_option is not None:
            result['instancePreChargingOption'] = self.instance_pre_charging_option.to_dict()
        if self.delete_option is not None:
            result['deleteOption'] = self.delete_option.to_dict()
        if self.deploy_custom_config is not None:
            result['deployCustomConfig'] = self.deploy_custom_config.to_dict()
        if self.tags is not None:
            result['tags'] = [i.to_dict() for i in self.tags]
        if self.labels is not None:
            result['labels'] = self.labels
        if self.taints is not None:
            result['taints'] = [i.to_dict() for i in self.taints]
        if self.annotations is not None:
            result['annotations'] = self.annotations
        if self.bid is not None:
            result['bid'] = self.bid
        if self.bid_option is not None:
            result['bidOption'] = self.bid_option.to_dict()
        if self.is_open_hostname_domain is not None:
            result['isOpenHostnameDomain'] = self.is_open_hostname_domain
        if self.ehc_cluster_id is not None:
            result['ehcClusterId'] = self.ehc_cluster_id
        if self.iam_role is not None:
            result['iamRole'] = self.iam_role.to_dict()
        if self.kata_type is not None:
            result['kataType'] = self.kata_type
        if self.kata_version is not None:
            result['kataVersion'] = self.kata_version
        if self.check_gpu_driver is not None:
            result['checkGPUDriver'] = self.check_gpu_driver
        if self.nvidia_container_toolkit_version is not None:
            result['nvidiaContainerToolkitVersion'] = self.nvidia_container_toolkit_version
        if self.xpu_container_toolkit_version is not None:
            result['xpuContainerToolkitVersion'] = self.xpu_container_toolkit_version
        if self.scale_down_disabled is not None:
            result['scaleDownDisabled'] = self.scale_down_disabled
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InstanceSpec

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('cceInstanceID') is not None:
            self.cce_instance_id = m.get('cceInstanceID')
        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')
        if m.get('runtimeType') is not None:
            self.runtime_type = m.get('runtimeType')
        if m.get('runtimeVersion') is not None:
            self.runtime_version = m.get('runtimeVersion')
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('clusterRole') is not None:
            self.cluster_role = m.get('clusterRole')
        if m.get('instanceGroupID') is not None:
            self.instance_group_id = m.get('instanceGroupID')
        if m.get('instanceGroupName') is not None:
            self.instance_group_name = m.get('instanceGroupName')
        if m.get('masterType') is not None:
            self.master_type = m.get('masterType')
        if m.get('existed') is not None:
            self.existed = m.get('existed')
        if m.get('existedOption') is not None:
            self.existed_option = ExistedOption().from_dict(m.get('existedOption'))
        if m.get('machineType') is not None:
            self.machine_type = m.get('machineType')
        if m.get('instanceType') is not None:
            self.instance_type = m.get('instanceType')
        if m.get('deploySetID') is not None:
            self.deploy_set_id = m.get('deploySetID')
        if m.get('deploySetIDs') is not None:
            self.deploy_set_ids = m.get('deploySetIDs')
        if m.get('autoSnapshotID') is not None:
            self.auto_snapshot_id = m.get('autoSnapshotID')
        if m.get('bbcOption') is not None:
            self.bbc_option = BBCOption().from_dict(m.get('bbcOption'))
        if m.get('hpasOption') is not None:
            self.hpas_option = HPASOption().from_dict(m.get('hpasOption'))
        if m.get('becOption') is not None:
            self.bec_option = BECOption().from_dict(m.get('becOption'))
        if m.get('aiInfraOption') is not None:
            self.ai_infra_option = AIInfraOption().from_dict(m.get('aiInfraOption'))
        if m.get('ultraServerOption') is not None:
            self.ultra_server_option = UltraServerOption().from_dict(m.get('ultraServerOption'))
        if m.get('vpcConfig') is not None:
            self.vpc_config = VPCConfig().from_dict(m.get('vpcConfig'))
        if m.get('instanceResource') is not None:
            self.instance_resource = InstanceResource().from_dict(m.get('instanceResource'))
        if m.get('imageID') is not None:
            self.image_id = m.get('imageID')
        if m.get('instanceOS') is not None:
            self.instance_os = InstanceOS().from_dict(m.get('instanceOS'))
        if m.get('needEIP') is not None:
            self.need_eip = m.get('needEIP')
        if m.get('relationTag') is not None:
            self.relation_tag = m.get('relationTag')
        if m.get('userData') is not None:
            self.user_data = m.get('userData')
        if m.get('eipOption') is not None:
            self.eip_option = EIPOption().from_dict(m.get('eipOption'))
        if m.get('adminPassword') is not None:
            self.admin_password = m.get('adminPassword')
        if m.get('sshKeyID') is not None:
            self.ssh_key_id = m.get('sshKeyID')
        if m.get('instanceChargingType') is not None:
            self.instance_charging_type = m.get('instanceChargingType')
        if m.get('instancePreChargingOption') is not None:
            self.instance_pre_charging_option = InstancePreChargingOption().from_dict(
                m.get('instancePreChargingOption')
            )
        if m.get('deleteOption') is not None:
            self.delete_option = DeleteOption().from_dict(m.get('deleteOption'))
        if m.get('deployCustomConfig') is not None:
            self.deploy_custom_config = DeployCustomConfig().from_dict(m.get('deployCustomConfig'))
        if m.get('tags') is not None:
            self.tags = [Tag().from_dict(i) for i in m.get('tags')]
        if m.get('labels') is not None:
            self.labels = m.get('labels')
        if m.get('taints') is not None:
            self.taints = [Taint().from_dict(i) for i in m.get('taints')]
        if m.get('annotations') is not None:
            self.annotations = m.get('annotations')
        if m.get('bid') is not None:
            self.bid = m.get('bid')
        if m.get('bidOption') is not None:
            self.bid_option = BidOption().from_dict(m.get('bidOption'))
        if m.get('isOpenHostnameDomain') is not None:
            self.is_open_hostname_domain = m.get('isOpenHostnameDomain')
        if m.get('ehcClusterId') is not None:
            self.ehc_cluster_id = m.get('ehcClusterId')
        if m.get('iamRole') is not None:
            self.iam_role = IAMRole().from_dict(m.get('iamRole'))
        if m.get('kataType') is not None:
            self.kata_type = m.get('kataType')
        if m.get('kataVersion') is not None:
            self.kata_version = m.get('kataVersion')
        if m.get('checkGPUDriver') is not None:
            self.check_gpu_driver = m.get('checkGPUDriver')
        if m.get('nvidiaContainerToolkitVersion') is not None:
            self.nvidia_container_toolkit_version = m.get('nvidiaContainerToolkitVersion')
        if m.get('xpuContainerToolkitVersion') is not None:
            self.xpu_container_toolkit_version = m.get('xpuContainerToolkitVersion')
        if m.get('scaleDownDisabled') is not None:
            self.scale_down_disabled = m.get('scaleDownDisabled')
        return self
