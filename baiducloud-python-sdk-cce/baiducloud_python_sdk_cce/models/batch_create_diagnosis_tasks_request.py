"""
Request entity for BatchCreateDiagnosisTasksRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_cce.models.target import Target


class BatchCreateDiagnosisTasksRequest(AbstractModel):
    """
    Request entity for BatchCreateDiagnosisTasksRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, type, targets):
        """
        Initialize BatchCreateDiagnosisTasksRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param type: 诊断类型，批量诊断仅支持 node
        :type type: str (required)

        :param targets: 诊断对象列表，每个元素仅需设置 nodeName，最多 20 个
        :type targets: List[Target] (required)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.type = type
        self.targets = targets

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
        if self.type is not None:
            result['type'] = self.type
        if self.targets is not None:
            result['targets'] = [i.to_dict() for i in self.targets]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: BatchCreateDiagnosisTasksRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('targets') is not None:
            self.targets = [Target().from_dict(i) for i in m.get('targets')]
        return self
