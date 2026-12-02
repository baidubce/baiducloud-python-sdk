"""
Request entity for ParseSampleLogV3Request information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_bls.models.process_config import ProcessConfig


class ParseSampleLogV3Request(AbstractModel):
    """
    Request entity for ParseSampleLogV3Request operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, parse, process_type, process_config):
        """
        Initialize ParseSampleLogV3Request request entity.

        :param parse: parse parameter
        :type parse: str (required)

        :param process_type: process_type parameter
        :type process_type: str (required)

        :param process_config: process_config parameter
        :type process_config: ProcessConfig (required)
        """
        super().__init__()
        self.parse = parse
        self.process_type = process_type
        self.process_config = process_config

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
        if self.process_type is not None:
            result['processType'] = self.process_type
        if self.process_config is not None:
            result['processConfig'] = self.process_config.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ParseSampleLogV3Request

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('parse') is not None:
            self.parse = m.get('parse')
        if m.get('processType') is not None:
            self.process_type = m.get('processType')
        if m.get('processConfig') is not None:
            self.process_config = ProcessConfig().from_dict(m.get('processConfig'))
        return self
