"""
Request entity for DescribeGroupServiceAccessRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeGroupServiceAccessRequest(AbstractModel):
    """
    Request entity for DescribeGroupServiceAccessRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, service_group_id):
        """
        Initialize DescribeGroupServiceAccessRequest request entity.

        :param service_group_id: service_group_id parameter
        :type service_group_id: str (required)
        """
        super().__init__()
        self.service_group_id = service_group_id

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
        :rtype: DescribeGroupServiceAccessRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceGroupId') is not None:
            self.service_group_id = m.get('serviceGroupId')
        return self
