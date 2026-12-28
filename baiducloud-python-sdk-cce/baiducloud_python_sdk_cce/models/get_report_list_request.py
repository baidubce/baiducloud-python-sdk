"""
Request entity for GetReportListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class GetReportListRequest(AbstractModel):
    """
    Request entity for GetReportListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        cluster_id,
        page_no=None,
        page_size=None,
        order=None,
        order_by=None,
        inspection_type=None,
        inspection_status=None,
    ):
        """
        Initialize GetReportListRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param page_no: page_no parameter
        :type page_no: int (optional)

        :param page_size: page_size parameter
        :type page_size: int (optional)

        :param order: order parameter
        :type order: str (optional)

        :param order_by: order_by parameter
        :type order_by: str (optional)

        :param inspection_type: inspection_type parameter
        :type inspection_type: str (optional)

        :param inspection_status: inspection_status parameter
        :type inspection_status: str (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.page_no = page_no
        self.page_size = page_size
        self.order = order
        self.order_by = order_by
        self.inspection_type = inspection_type
        self.inspection_status = inspection_status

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
        :rtype: GetReportListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('inspectionType') is not None:
            self.inspection_type = m.get('inspectionType')
        if m.get('inspectionStatus') is not None:
            self.inspection_status = m.get('inspectionStatus')
        return self
