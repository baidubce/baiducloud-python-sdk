"""
ExperimentRunEvaluatorRef information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.eval_result_parameter import EvalResultParameter


class ExperimentRunEvaluatorRef(AbstractModel):
    """
    ExperimentRunEvaluatorRef
    """

    def __init__(self, id=None, parameters=None):
        """
        Initialize ExperimentRunEvaluatorRef instance.

        :param id: 评估器 ID。
        :type id: str (optional)

        :param parameters: 实验运行时保存的评估器参数绑定。没有绑定参数时省略。
        :type parameters: List[EvalResultParameter] (optional)
        """
        super().__init__()
        self.id = id
        self.parameters = parameters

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
        if self.id is not None:
            result['id'] = self.id
        if self.parameters is not None:
            result['parameters'] = [i.to_dict() for i in self.parameters]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentRunEvaluatorRef

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('parameters') is not None:
            self.parameters = [EvalResultParameter().from_dict(i) for i in m.get('parameters')]
        return self
