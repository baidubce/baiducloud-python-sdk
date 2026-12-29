"""
Cluster information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.cluster_spec import ClusterSpec

from baiducloud_python_sdk_cce.models.cluster_status import ClusterStatus


class Cluster(AbstractModel):
    """
    Cluster
    """

    def __init__(self, spec=None, status=None, created_at=None, updated_at=None):
        """
        Initialize Cluster instance.

        :param spec: spec attribute
        :type spec: ClusterSpec (optional)

        :param status: status attribute
        :type status: ClusterStatus (optional)

        :param created_at: 创建时间
        :type created_at: str (optional)

        :param updated_at: 更新时间
        :type updated_at: str (optional)
        """
        super().__init__()
        self.spec = spec
        self.status = status
        self.created_at = created_at
        self.updated_at = updated_at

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
        if self.spec is not None:
            result['spec'] = self.spec.to_dict()
        if self.status is not None:
            result['status'] = self.status.to_dict()
        if self.created_at is not None:
            result['createdAt'] = self.created_at
        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Cluster

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('spec') is not None:
            self.spec = ClusterSpec().from_dict(m.get('spec'))
        if m.get('status') is not None:
            self.status = ClusterStatus().from_dict(m.get('status'))
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')
        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')
        return self
