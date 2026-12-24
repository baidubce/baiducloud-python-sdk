"""
PFSConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PFSConfig(AbstractModel):
    """
    PFSConfig
    """

    def __init__(
        self,
        instance_id=None,
        source_path=None,
        instance_type=None,
        host_mount_path=None,
        mount_target_id=None,
        cluster_ip=None,
        client_id=None,
        cluster_port=None,
    ):
        """
        Initialize PFSConfig instance.

        :param instance_id: PFS实例ID，推荐填写；兼容旧PFS客户端ID，instanceId与clientID至少填写一个
        :type instance_id: str (optional)

        :param source_path: 必填。文件在pfs中的路径
        :type source_path: str (optional)

        :param instance_type: 选填。pfs存储介质版本，如plusl2（极速型L2）
        :type instance_type: str (optional)

        :param host_mount_path: 选填。节点上的挂载路径
        :type host_mount_path: str (optional)

        :param mount_target_id: 选填。挂载点ID列表
        :type mount_target_id: List[str] (optional)

        :param cluster_ip: 选填。pfs集群IP
        :type cluster_ip: str (optional)

        :param client_id: 选填。pfs客户端ID
        :type client_id: str (optional)

        :param cluster_port: 选填。pfs集群端口
        :type cluster_port: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.source_path = source_path
        self.instance_type = instance_type
        self.host_mount_path = host_mount_path
        self.mount_target_id = mount_target_id
        self.cluster_ip = cluster_ip
        self.client_id = client_id
        self.cluster_port = cluster_port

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
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id
        if self.source_path is not None:
            result['sourcePath'] = self.source_path
        if self.instance_type is not None:
            result['instanceType'] = self.instance_type
        if self.host_mount_path is not None:
            result['hostMountPath'] = self.host_mount_path
        if self.mount_target_id is not None:
            result['mountTargetId'] = self.mount_target_id
        if self.cluster_ip is not None:
            result['clusterIP'] = self.cluster_ip
        if self.client_id is not None:
            result['clientID'] = self.client_id
        if self.cluster_port is not None:
            result['clusterPort'] = self.cluster_port
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PFSConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('sourcePath') is not None:
            self.source_path = m.get('sourcePath')
        if m.get('instanceType') is not None:
            self.instance_type = m.get('instanceType')
        if m.get('hostMountPath') is not None:
            self.host_mount_path = m.get('hostMountPath')
        if m.get('mountTargetId') is not None:
            self.mount_target_id = m.get('mountTargetId')
        if m.get('clusterIP') is not None:
            self.cluster_ip = m.get('clusterIP')
        if m.get('clientID') is not None:
            self.client_id = m.get('clientID')
        if m.get('clusterPort') is not None:
            self.cluster_port = m.get('clusterPort')
        return self
