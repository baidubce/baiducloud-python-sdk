"""
Request entity for ParseSampleLogV3Response information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_bls.models.field_info import FieldInfo


class ParseSampleLogV3Response(BceResponse):
    """
    ParseSampleLogV3Response
    """

    def __init__(self, process_type=None, field_list=None):
        """
        Initialize ParseSampleLogV3Response response.

        :param process_type: process_type field
        :type process_type: str (optional)

        :param field_list: 解析出的字段
        :type field_list: List[FieldInfo] (optional)
        """
        super().__init__()
        self.process_type = process_type
        self.field_list = field_list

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
        if self.process_type is not None:
            result['processType'] = self.process_type
        if self.field_list is not None:
            result['fieldList'] = [i.to_dict() for i in self.field_list]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ParseSampleLogV3Response

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('processType') is not None:
            self.process_type = m.get('processType')
        if m.get('fieldList') is not None:
            self.field_list = [FieldInfo().from_dict(i) for i in m.get('fieldList')]
        return self
