"""
Request entity for DeleteModelServiceRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DeleteModelServiceRequest(AbstractModel):
    """
    Request entity for DeleteModelServiceRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, service_id):
        """
        Initialize DeleteModelServiceRequest request entity.

        :param service_id: 自建模型资源 ID（ms- 前缀）。
        :type service_id: str (required)
        """
        super().__init__()
        self.service_id = service_id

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
        if self.service_id is not None:
            result['serviceId'] = self.service_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DeleteModelServiceRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')
        return self
