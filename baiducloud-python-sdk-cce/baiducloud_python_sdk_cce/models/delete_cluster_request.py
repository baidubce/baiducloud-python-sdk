"""
Request entity for DeleteClusterRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DeleteClusterRequest(AbstractModel):
    """
    Request entity for DeleteClusterRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, delete_resource=None, delete_cds_snapshot=None, move_out=None):
        """
        Initialize DeleteClusterRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param delete_resource: delete_resource parameter
        :type delete_resource: bool (optional)

        :param delete_cds_snapshot: delete_cds_snapshot parameter
        :type delete_cds_snapshot: bool (optional)

        :param move_out: move_out parameter
        :type move_out: bool (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.delete_resource = delete_resource
        self.delete_cds_snapshot = delete_cds_snapshot
        self.move_out = move_out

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DeleteClusterRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('deleteResource') is not None:
            self.delete_resource = m.get('deleteResource')
        if m.get('deleteCDSSnapshot') is not None:
            self.delete_cds_snapshot = m.get('deleteCDSSnapshot')
        if m.get('moveOut') is not None:
            self.move_out = m.get('moveOut')
        return self
