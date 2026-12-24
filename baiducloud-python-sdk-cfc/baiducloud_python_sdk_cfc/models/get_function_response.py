"""
Response model for GetFunctionResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cfc.models.code_storage import CodeStorage
from baiducloud_python_sdk_cfc.models.function_configuration import FunctionConfiguration


class GetFunctionResponse(BceResponse):
    """
    GetFunctionResponse
    """

    def __init__(self, code=None, configuration=None, concurrency=None):
        """
        Initialize GetFunctionResponse response.

        :param code: code field
        :type code: CodeStorage (optional)

        :param configuration: configuration field
        :type configuration: FunctionConfiguration (optional)

        :param concurrency: 预留并发度配置。键 ReservedConcurrentExecutions 对应预留并发执行数。未配置时省略。
        :type concurrency: Dict[str, int] (optional)
        """
        super().__init__()
        self.code = code
        self.configuration = configuration
        self.concurrency = concurrency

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
        if self.code is not None:
            result['Code'] = self.code.to_dict()
        if self.configuration is not None:
            result['Configuration'] = self.configuration.to_dict()
        if self.concurrency is not None:
            result['Concurrency'] = self.concurrency
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetFunctionResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Code') is not None:
            self.code = CodeStorage().from_dict(m.get('Code'))
        if m.get('Configuration') is not None:
            self.configuration = FunctionConfiguration().from_dict(m.get('Configuration'))
        if m.get('Concurrency') is not None:
            self.concurrency = m.get('Concurrency')
        return self
