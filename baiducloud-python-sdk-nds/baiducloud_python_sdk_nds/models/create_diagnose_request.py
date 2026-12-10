"""
Request entity for CreateDiagnoseRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateDiagnoseRequest(AbstractModel):
    """
    Request entity for CreateDiagnoseRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, resource_instance_id, resource_type, resource_region, client_token=None, description=None):
        """
        Initialize CreateDiagnoseRequest request entity.

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param resource_instance_id: 待诊断的实例ID
        :type resource_instance_id: str (required)

        :param resource_type: resource_type parameter
        :type resource_type: str (required)

        :param resource_region: resource_region parameter
        :type resource_region: str (required)

        :param description: 诊断任务描述信息，长度不超过256个字符
        :type description: str (optional)
        """
        super().__init__()
        self.client_token = client_token
        self.resource_instance_id = resource_instance_id
        self.resource_type = resource_type
        self.resource_region = resource_region
        self.description = description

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
        if self.resource_instance_id is not None:
            result['resourceInstanceId'] = self.resource_instance_id
        if self.resource_type is not None:
            result['resourceType'] = self.resource_type
        if self.resource_region is not None:
            result['resourceRegion'] = self.resource_region
        if self.description is not None:
            result['description'] = self.description
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateDiagnoseRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('resourceInstanceId') is not None:
            self.resource_instance_id = m.get('resourceInstanceId')
        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')
        if m.get('resourceRegion') is not None:
            self.resource_region = m.get('resourceRegion')
        if m.get('description') is not None:
            self.description = m.get('description')
        return self
