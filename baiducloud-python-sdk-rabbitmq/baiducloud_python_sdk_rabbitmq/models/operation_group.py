"""
OperationGroup information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class OperationGroup(AbstractModel):
    """
    OperationGroup
    """

    def __init__(self, group_name=None, state=None, analysis=None, diagnosis=None):
        """
        Initialize OperationGroup instance.

        :param group_name: 分组名称。
        :type group_name: str (optional)

        :param state: 分组执行状态。操作暂停时，原先正在执行的分组显示 `SUSPENDED`，其他分组的状态可能为 `null`。
        :type state: str (optional)

        :param analysis: 分组是否有诊断信息或细分步骤。默认值为 `false`。
        :type analysis: bool (optional)

        :param diagnosis: 诊断结果。无诊断信息时可为 `null`。`UNKNOWN_FAILED` 表示没有进一步的失败原因。
        :type diagnosis: str (optional)
        """
        super().__init__()
        self.group_name = group_name
        self.state = state
        self.analysis = analysis
        self.diagnosis = diagnosis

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
        if self.group_name is not None:
            result['groupName'] = self.group_name
        if self.state is not None:
            result['state'] = self.state
        if self.analysis is not None:
            result['analysis'] = self.analysis
        if self.diagnosis is not None:
            result['diagnosis'] = self.diagnosis
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: OperationGroup

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('groupName') is not None:
            self.group_name = m.get('groupName')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('analysis') is not None:
            self.analysis = m.get('analysis')
        if m.get('diagnosis') is not None:
            self.diagnosis = m.get('diagnosis')
        return self
