"""
Request entity for CreateDiagnosisTaskRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_cce.models.target import Target
from baiducloud_python_sdk_cce.models.existed_option import ExistedOption


class CreateDiagnosisTaskRequest(AbstractModel):
    """
    Request entity for CreateDiagnosisTaskRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, type, target, existed_option=None):
        """
        Initialize CreateDiagnosisTaskRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param type: 诊断类型，可选 [ pod, node ]
        :type type: str (required)

        :param target: target parameter
        :type target: Target (required)

        :param existed_option: existed_option parameter
        :type existed_option: ExistedOption (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.type = type
        self.target = target
        self.existed_option = existed_option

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
        if self.target is not None:
            result['target'] = self.target.to_dict()
        if self.existed_option is not None:
            result['existedOption'] = self.existed_option.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateDiagnosisTaskRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('target') is not None:
            self.target = Target().from_dict(m.get('target'))
        if m.get('existedOption') is not None:
            self.existed_option = ExistedOption().from_dict(m.get('existedOption'))
        return self
