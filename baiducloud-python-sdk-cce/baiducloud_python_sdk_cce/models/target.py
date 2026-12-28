"""
Target information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Target(AbstractModel):
    """
    Target
    """

    def __init__(self, node_name=None, namespace=None, pod_name=None):
        """
        Initialize Target instance.

        :param node_name: 必填。节点名或 Pod 所在节点名。节点诊断支持批量选择多个节点，但每次最多选择 20 个
        :type node_name: str (optional)

        :param namespace: Pod 诊断时必填。Pod 的命名空间，仅支持单个命名空间
        :type namespace: str (optional)

        :param pod_name: Pod 诊断时必填。Pod 名，仅支持单个 Pod
        :type pod_name: str (optional)
        """
        super().__init__()
        self.node_name = node_name
        self.namespace = namespace
        self.pod_name = pod_name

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
        if self.node_name is not None:
            result['nodeName'] = self.node_name
        if self.namespace is not None:
            result['namespace'] = self.namespace
        if self.pod_name is not None:
            result['podName'] = self.pod_name
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Target

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('nodeName') is not None:
            self.node_name = m.get('nodeName')
        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')
        if m.get('podName') is not None:
            self.pod_name = m.get('podName')
        return self
