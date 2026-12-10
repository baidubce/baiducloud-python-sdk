"""
DiagnosisItem information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DiagnosisItem(AbstractModel):
    """
    DiagnosisItem
    """

    def __init__(self, item_name=None, item_status=None, abnormal_result=None):
        """
        Initialize DiagnosisItem instance.

        :param item_name: 诊断项名称
        :type item_name: str (optional)

        :param item_status: 诊断项结果，取值范围：normal（正常）、warning（告警）、critical（严重）
        :type item_status: str (optional)

        :param abnormal_result: 异常结果中文信息
        :type abnormal_result: str (optional)
        """
        super().__init__()
        self.item_name = item_name
        self.item_status = item_status
        self.abnormal_result = abnormal_result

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
        if self.item_name is not None:
            result['itemName'] = self.item_name
        if self.item_status is not None:
            result['itemStatus'] = self.item_status
        if self.abnormal_result is not None:
            result['abnormalResult'] = self.abnormal_result
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DiagnosisItem

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('itemName') is not None:
            self.item_name = m.get('itemName')
        if m.get('itemStatus') is not None:
            self.item_status = m.get('itemStatus')
        if m.get('abnormalResult') is not None:
            self.abnormal_result = m.get('abnormalResult')
        return self
