"""
ClusterDetail information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_rabbitmq.models.provisioned_info import ProvisionedInfo

from baiducloud_python_sdk_rabbitmq.models.tag import Tag


class ClusterDetail(AbstractModel):
    """
    ClusterDetail
    """

    def __init__(
        self,
        cluster_id=None,
        cluster_sid=None,
        name=None,
        description=None,
        account_id=None,
        region=None,
        type=None,
        mode=None,
        state=None,
        provisioned=None,
        tags=None,
        create_time=None,
    ):
        """
        Initialize ClusterDetail instance.

        :param cluster_id: 集群 ID。
        :type cluster_id: str (optional)

        :param cluster_sid: 集群短 ID。调用需要集群 ID 的接口时，请使用 `clusterId`。
        :type cluster_sid: str (optional)

        :param name: 集群名称。
        :type name: str (optional)

        :param description: 集群描述。
        :type description: str (optional)

        :param account_id: 集群所属账号 ID。
        :type account_id: str (optional)

        :param region: 地域标识，例如 `bj`。
        :type region: str (optional)

        :param type: 集群类型，当前为 `PROVISIONED`。
        :type type: str (optional)

        :param mode: 部署模式，取值为 `HP` 或 `HA`。
        :type mode: str (optional)

        :param state: state attribute
        :type state: str (optional)

        :param provisioned: provisioned attribute
        :type provisioned: ProvisionedInfo (optional)

        :param tags: 集群标签列表。查询到的标签为空时返回空数组，未获取标签信息时省略该字段。
        :type tags: List[Tag] (optional)

        :param create_time: 集群创建时间，使用 UTC 时间。
        :type create_time: str (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.cluster_sid = cluster_sid
        self.name = name
        self.description = description
        self.account_id = account_id
        self.region = region
        self.type = type
        self.mode = mode
        self.state = state
        self.provisioned = provisioned
        self.tags = tags
        self.create_time = create_time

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
            result['clusterId'] = self.cluster_id
        if self.cluster_sid is not None:
            result['clusterSid'] = self.cluster_sid
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.account_id is not None:
            result['accountId'] = self.account_id
        if self.region is not None:
            result['region'] = self.region
        if self.type is not None:
            result['type'] = self.type
        if self.mode is not None:
            result['mode'] = self.mode
        if self.state is not None:
            result['state'] = self.state
        if self.provisioned is not None:
            result['provisioned'] = self.provisioned.to_dict()
        if self.tags is not None:
            result['tags'] = [i.to_dict() for i in self.tags]
        if self.create_time is not None:
            result['createTime'] = self.create_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ClusterDetail

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterId') is not None:
            self.cluster_id = m.get('clusterId')
        if m.get('clusterSid') is not None:
            self.cluster_sid = m.get('clusterSid')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('accountId') is not None:
            self.account_id = m.get('accountId')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('provisioned') is not None:
            self.provisioned = ProvisionedInfo().from_dict(m.get('provisioned'))
        if m.get('tags') is not None:
            self.tags = [Tag().from_dict(i) for i in m.get('tags')]
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        return self
