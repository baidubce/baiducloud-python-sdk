"""
ValidationResult information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ValidationResult(AbstractModel):
    """
    ValidationResult
    """

    def __init__(self, finished_count=None, finished_bytes=None, failed_count=None):
        """
        Initialize ValidationResult instance.

        :param finished_count: 校验完成对象数
        :type finished_count: int (optional)

        :param finished_bytes: 校验完成字节数
        :type finished_bytes: int (optional)

        :param failed_count: 校验失败对象数
        :type failed_count: int (optional)
        """
        super().__init__()
        self.finished_count = finished_count
        self.finished_bytes = finished_bytes
        self.failed_count = failed_count

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.finished_count is not None:
            result['finishedCount'] = self.finished_count
        if self.finished_bytes is not None:
            result['finishedBytes'] = self.finished_bytes
        if self.failed_count is not None:
            result['failedCount'] = self.failed_count
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ValidationResult

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('finishedCount') is not None:
            self.finished_count = m.get('finishedCount')
        if m.get('finishedBytes') is not None:
            self.finished_bytes = m.get('finishedBytes')
        if m.get('failedCount') is not None:
            self.failed_count = m.get('failedCount')
        return self
