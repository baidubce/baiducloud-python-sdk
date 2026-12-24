"""
WhiteRuleListResponse information
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class WhiteRuleListResponse(BceResponse):
    """
    WhiteRuleListResponse
    """

    def __init__(self, success=None, status=None, result=None):
        """
        Initialize WhiteRuleListResponse instance.

        :param success:
        :type success: bool (optional)

        :param status:
        :type status: int (optional)

        :param result:
        :type result: object (optional)
        """
        super().__init__()
        self.success = success
        self.status = status
        self.result = result

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        Includes metadata from the parent BceResponse class.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.success is not None:
            result['success'] = self.success
        if self.status is not None:
            result['status'] = self.status
        if self.result is not None:
            result['result'] = self.result
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: WhiteRuleListResponse

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('result') is not None:
            self.result = m.get('result')
        return self
