"""
DiagnosisReportItem information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DiagnosisReportItem(AbstractModel):
    """
    DiagnosisReportItem
    """

    def __init__(
        self,
        item_id=None,
        result=None,
        composed_result=None,
        value=None,
        exact_message=None,
        item_name_zh=None,
        description=None,
        suggestion=None,
        grade=None,
        enable=None,
    ):
        """
        Initialize DiagnosisReportItem instance.

        :param item_id: 诊断项 ID
        :type item_id: int (optional)

        :param result: 诊断是否通过，true 表示通过，false 表示不通过
        :type result: bool (optional)

        :param composed_result: 复合结果（result 与 grade 组合后的结果），正常时为 normal
        :type composed_result: str (optional)

        :param value: 诊断项结果信息，正常时为 Normal，异常时为错误信息
        :type value: str (optional)

        :param exact_message: 错误信息
        :type exact_message: str (optional)

        :param item_name_zh: 诊断项中文名
        :type item_name_zh: str (optional)

        :param description: 诊断项描述
        :type description: str (optional)

        :param suggestion: 诊断项修复建议
        :type suggestion: str (optional)

        :param grade: 诊断项等级，可选 [ warning（警告）, error（异常） ]
        :type grade: str (optional)

        :param enable: 诊断项是否启用
        :type enable: bool (optional)
        """
        super().__init__()
        self.item_id = item_id
        self.result = result
        self.composed_result = composed_result
        self.value = value
        self.exact_message = exact_message
        self.item_name_zh = item_name_zh
        self.description = description
        self.suggestion = suggestion
        self.grade = grade
        self.enable = enable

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
        if self.item_id is not None:
            result['itemId'] = self.item_id
        if self.result is not None:
            result['result'] = self.result
        if self.composed_result is not None:
            result['composedResult'] = self.composed_result
        if self.value is not None:
            result['value'] = self.value
        if self.exact_message is not None:
            result['exactMessage'] = self.exact_message
        if self.item_name_zh is not None:
            result['itemNameZH'] = self.item_name_zh
        if self.description is not None:
            result['description'] = self.description
        if self.suggestion is not None:
            result['suggestion'] = self.suggestion
        if self.grade is not None:
            result['grade'] = self.grade
        if self.enable is not None:
            result['enable'] = self.enable
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DiagnosisReportItem

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('itemId') is not None:
            self.item_id = m.get('itemId')
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('composedResult') is not None:
            self.composed_result = m.get('composedResult')
        if m.get('value') is not None:
            self.value = m.get('value')
        if m.get('exactMessage') is not None:
            self.exact_message = m.get('exactMessage')
        if m.get('itemNameZH') is not None:
            self.item_name_zh = m.get('itemNameZH')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('suggestion') is not None:
            self.suggestion = m.get('suggestion')
        if m.get('grade') is not None:
            self.grade = m.get('grade')
        if m.get('enable') is not None:
            self.enable = m.get('enable')
        return self
