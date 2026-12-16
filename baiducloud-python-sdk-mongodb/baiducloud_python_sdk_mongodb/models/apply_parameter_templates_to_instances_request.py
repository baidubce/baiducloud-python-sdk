"""
Request entity for ApplyParameterTemplatesToInstancesRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ApplyParameterTemplatesToInstancesRequest(AbstractModel):
    """
    Request entity for ApplyParameterTemplatesToInstancesRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, instance_id, template_id, execution_mode=None):
        """
        Initialize ApplyParameterTemplatesToInstancesRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param template_id: 参数模板 ID。
        :type template_id: str (required)

        :param execution_mode: 执行方式。`atOnce`：立即执行；`duringMaintenance`：维护窗口执行。
        :type execution_mode: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.template_id = template_id
        self.execution_mode = execution_mode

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
        if self.template_id is not None:
            result['templateId'] = self.template_id
        if self.execution_mode is not None:
            result['executionMode'] = self.execution_mode
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ApplyParameterTemplatesToInstancesRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('templateId') is not None:
            self.template_id = m.get('templateId')
        if m.get('executionMode') is not None:
            self.execution_mode = m.get('executionMode')
        return self
