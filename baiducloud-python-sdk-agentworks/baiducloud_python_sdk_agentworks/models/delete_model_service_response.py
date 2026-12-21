"""
Request entity for DeleteModelServiceResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class DeleteModelServiceResponse(BceResponse):
    """
    DeleteModelServiceResponse
    """

    def __init__(self, service_id=None, model_name=None):
        """
        Initialize DeleteModelServiceResponse response.

        :param service_id: 被删除的自建模型资源 ID。
        :type service_id: str (optional)

        :param model_name: 被删除的模型名称。
        :type model_name: str (optional)
        """
        super().__init__()
        self.service_id = service_id
        self.model_name = model_name

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.service_id is not None:
            result['serviceId'] = self.service_id
        if self.model_name is not None:
            result['modelName'] = self.model_name
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DeleteModelServiceResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')
        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')
        return self
