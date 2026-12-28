"""
InspectionItemInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InspectionItemInfo(AbstractModel):
    """
    InspectionItemInfo
    """

    def __init__(
        self,
        item_name_zh=None,
        item_id=None,
        result=None,
        effect=None,
        suggestion=None,
        grade=None,
        composed_result=None,
    ):
        """
        Initialize InspectionItemInfo instance.

        :param item_name_zh: 巡检项中文名/解释说明
        :type item_name_zh: str (optional)

        :param item_id: 巡检项 ID
        :type item_id: int (optional)

        :param result: 巡检结果，可选 [ normal（正常）, abnormal（异常）, unknown（未知） ]
        :type result: str (optional)

        :param effect: 异常影响
        :type effect: str (optional)

        :param suggestion: 修复建议
        :type suggestion: str (optional)

        :param grade: grade attribute
        :type grade: str (optional)

        :param composed_result: 复合结果，可选 [ normal, lowRisk, mediumRisk, highRisk ]
        :type composed_result: str (optional)
        """
        super().__init__()
        self.item_name_zh = item_name_zh
        self.item_id = item_id
        self.result = result
        self.effect = effect
        self.suggestion = suggestion
        self.grade = grade
        self.composed_result = composed_result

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
        if self.item_name_zh is not None:
            result['itemNameZH'] = self.item_name_zh
        if self.item_id is not None:
            result['itemId'] = self.item_id
        if self.result is not None:
            result['result'] = self.result
        if self.effect is not None:
            result['effect'] = self.effect
        if self.suggestion is not None:
            result['suggestion'] = self.suggestion
        if self.grade is not None:
            result['grade'] = self.grade
        if self.composed_result is not None:
            result['composedResult'] = self.composed_result
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InspectionItemInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('itemNameZH') is not None:
            self.item_name_zh = m.get('itemNameZH')
        if m.get('itemId') is not None:
            self.item_id = m.get('itemId')
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('effect') is not None:
            self.effect = m.get('effect')
        if m.get('suggestion') is not None:
            self.suggestion = m.get('suggestion')
        if m.get('grade') is not None:
            self.grade = m.get('grade')
        if m.get('composedResult') is not None:
            self.composed_result = m.get('composedResult')
        return self
