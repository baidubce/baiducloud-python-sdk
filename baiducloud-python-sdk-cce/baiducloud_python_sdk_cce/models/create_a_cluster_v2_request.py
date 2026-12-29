"""
Request entity for CreateAClusterV2Request information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_cce.models.cluster_spec import ClusterSpec
from baiducloud_python_sdk_cce.models.instance_set import InstanceSet
from baiducloud_python_sdk_cce.models.instance_set import InstanceSet
from baiducloud_python_sdk_cce.models.create_cluster_options import CreateClusterOptions


class CreateAClusterV2Request(AbstractModel):
    """
    Request entity for CreateAClusterV2Request operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster, options, masters=None, nodes=None):
        """
        Initialize CreateAClusterV2Request request entity.

        :param cluster: cluster parameter
        :type cluster: ClusterSpec (required)

        :param masters: 集群 Master 配置，支持异构组合。当集群类型为托管型时无需设置该参数
        :type masters: List[InstanceSet] (optional)

        :param nodes: 集群 Worker 配置，支持异构组合。不设置此参数时将会创建仅有 Master 的集群
        :type nodes: List[InstanceSet] (optional)

        :param options: options parameter
        :type options: CreateClusterOptions (required)
        """
        super().__init__()
        self.cluster = cluster
        self.masters = masters
        self.nodes = nodes
        self.options = options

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
        if self.cluster is not None:
            result['cluster'] = self.cluster.to_dict()
        if self.masters is not None:
            result['masters'] = [i.to_dict() for i in self.masters]
        if self.nodes is not None:
            result['nodes'] = [i.to_dict() for i in self.nodes]
        if self.options is not None:
            result['options'] = self.options.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateAClusterV2Request

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('cluster') is not None:
            self.cluster = ClusterSpec().from_dict(m.get('cluster'))
        if m.get('masters') is not None:
            self.masters = [InstanceSet().from_dict(i) for i in m.get('masters')]
        if m.get('nodes') is not None:
            self.nodes = [InstanceSet().from_dict(i) for i in m.get('nodes')]
        if m.get('options') is not None:
            self.options = CreateClusterOptions().from_dict(m.get('options'))
        return self
