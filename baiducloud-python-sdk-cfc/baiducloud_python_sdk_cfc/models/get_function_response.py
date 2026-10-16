"""Response entity for getting one CFC function."""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cfc.models.code import Code
from baiducloud_python_sdk_cfc.models.function_configuration import FunctionConfiguration


class GetFunctionResponse(BceResponse):
    """Function code location and configuration."""

    def __init__(self, code=None, configuration=None):
        BceResponse.__init__(self)
        self.code = code
        self.configuration = configuration

    def to_dict(self):
        """Convert the function response to a dictionary.

        :return: Dictionary containing response metadata, code, and configuration
        :rtype: dict
        """

        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.code is not None:
            result['Code'] = self.code.to_dict()
        if self.configuration is not None:
            result['Configuration'] = self.configuration.to_dict()
        return result

    def from_dict(self, m):
        """Populate the function response from a dictionary.

        :param m: Dictionary containing function code and configuration
        :type m: dict
        :return: This response instance populated from the dictionary
        :rtype: GetFunctionResponse
        """

        m = m or dict()
        if m.get('Code') is not None:
            self.code = Code().from_dict(m.get('Code'))
        if m.get('Configuration') is not None:
            self.configuration = FunctionConfiguration().from_dict(m.get('Configuration'))
        return self
