"""
Request entity for InvocationsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InvocationsRequest(AbstractModel):
    """
    Request entity for InvocationsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, function_name, invocation_type=None, log_type=None, qualifier=None, body=None):
        """
        Initialize InvocationsRequest request entity.

        :param function_name: function_name parameter
        :type function_name: str (required)

        :param invocation_type: invocation_type parameter
        :type invocation_type: str (optional)

        :param log_type: log_type parameter
        :type log_type: str (optional)

        :param qualifier: qualifier parameter
        :type qualifier: str (optional)

        :param body: body parameter
        :type body: bytearray (optional)
        """
        super().__init__()
        self.function_name = function_name
        self.invocation_type = invocation_type
        self.log_type = log_type
        self.qualifier = qualifier
        self.body = body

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
        if self.body is not None:
            result['Body'] = self.body
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InvocationsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('InvocationType') is not None:
            self.invocation_type = m.get('InvocationType')
        if m.get('LogType') is not None:
            self.log_type = m.get('LogType')
        if m.get('Qualifier') is not None:
            self.qualifier = m.get('Qualifier')
        if m.get('Body') is not None:
            self.body = m.get('Body')
        return self
