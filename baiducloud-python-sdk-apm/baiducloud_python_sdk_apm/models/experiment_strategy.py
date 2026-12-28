"""
ExperimentStrategy information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.experiment_strategy_evaluation import ExperimentStrategyEvaluation


class ExperimentStrategy(AbstractModel):
    """
    ExperimentStrategy
    """

    def __init__(
        self,
        id=None,
        name=None,
        description=None,
        created_timestamp=None,
        updated_timestamp=None,
        dataset_id=None,
        dataset_name=None,
        evaluation=None,
        dataset_record_count=None,
    ):
        """
        Initialize ExperimentStrategy instance.

        :param id: 实验策略 ID。
        :type id: str (optional)

        :param name: 实验策略名称。
        :type name: str (optional)

        :param description: 策略描述。
        :type description: str (optional)

        :param created_timestamp: 创建时间，使用 UTC 时间。
        :type created_timestamp: str (optional)

        :param updated_timestamp: 最近更新时间，使用 UTC 时间。
        :type updated_timestamp: str (optional)

        :param dataset_id: 输入数据集ID。
        :type dataset_id: str (optional)

        :param dataset_name: 数据集名称。
        :type dataset_name: str (optional)

        :param evaluation: evaluation attribute
        :type evaluation: ExperimentStrategyEvaluation (optional)

        :param dataset_record_count: 数据集记录数。
        :type dataset_record_count: int (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.description = description
        self.created_timestamp = created_timestamp
        self.updated_timestamp = updated_timestamp
        self.dataset_id = dataset_id
        self.dataset_name = dataset_name
        self.evaluation = evaluation
        self.dataset_record_count = dataset_record_count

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
        if self.created_timestamp is not None:
            result['createdTimestamp'] = self.created_timestamp
        if self.updated_timestamp is not None:
            result['updatedTimestamp'] = self.updated_timestamp
        if self.dataset_id is not None:
            result['datasetId'] = self.dataset_id
        if self.dataset_name is not None:
            result['datasetName'] = self.dataset_name
        if self.evaluation is not None:
            result['evaluation'] = self.evaluation.to_dict()
        if self.dataset_record_count is not None:
            result['datasetRecordCount'] = self.dataset_record_count
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentStrategy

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
        if m.get('createdTimestamp') is not None:
            self.created_timestamp = m.get('createdTimestamp')
        if m.get('updatedTimestamp') is not None:
            self.updated_timestamp = m.get('updatedTimestamp')
        if m.get('datasetId') is not None:
            self.dataset_id = m.get('datasetId')
        if m.get('datasetName') is not None:
            self.dataset_name = m.get('datasetName')
        if m.get('evaluation') is not None:
            self.evaluation = ExperimentStrategyEvaluation().from_dict(m.get('evaluation'))
        if m.get('datasetRecordCount') is not None:
            self.dataset_record_count = m.get('datasetRecordCount')
        return self
