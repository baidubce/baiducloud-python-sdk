"""
Request entity for MinorVersionUpgradeRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class MinorVersionUpgradeRequest(AbstractModel):
    """
    Request entity for MinorVersionUpgradeRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, instance_id, execution_mode=None):
        """
        Initialize MinorVersionUpgradeRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param execution_mode: 执行方式。`duringMaintenance`：在维护时间窗口执行；不传：立即执行。
        :type execution_mode: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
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
        :rtype: MinorVersionUpgradeRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('executionMode') is not None:
            self.execution_mode = m.get('executionMode')
        return self
