"""
Skill information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Skill(AbstractModel):
    """
    Skill
    """

    def __init__(
        self,
        id=None,
        name=None,
        description=None,
        source=None,
        created_timestamp=None,
        updated_timestamp=None,
        ref_evaluator_count=None,
    ):
        """
        Initialize Skill instance.

        :param id: Skill ID。
        :type id: str (optional)

        :param name: Skill名称。
        :type name: str (optional)

        :param description: Skill 描述，最多 1000 字节，更新时整体覆盖。
        :type description: str (optional)

        :param source: skill来源。
        :type source: str (optional)

        :param created_timestamp: 创建时间，使用 UTC 时间。
        :type created_timestamp: str (optional)

        :param updated_timestamp: 最近更新时间，使用 UTC 时间。
        :type updated_timestamp: str (optional)

        :param ref_evaluator_count: 被评估器挂载的数量。
        :type ref_evaluator_count: int (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.description = description
        self.source = source
        self.created_timestamp = created_timestamp
        self.updated_timestamp = updated_timestamp
        self.ref_evaluator_count = ref_evaluator_count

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
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.source is not None:
            result['source'] = self.source
        if self.created_timestamp is not None:
            result['createdTimestamp'] = self.created_timestamp
        if self.updated_timestamp is not None:
            result['updatedTimestamp'] = self.updated_timestamp
        if self.ref_evaluator_count is not None:
            result['refEvaluatorCount'] = self.ref_evaluator_count
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Skill

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('createdTimestamp') is not None:
            self.created_timestamp = m.get('createdTimestamp')
        if m.get('updatedTimestamp') is not None:
            self.updated_timestamp = m.get('updatedTimestamp')
        if m.get('refEvaluatorCount') is not None:
            self.ref_evaluator_count = m.get('refEvaluatorCount')
        return self
