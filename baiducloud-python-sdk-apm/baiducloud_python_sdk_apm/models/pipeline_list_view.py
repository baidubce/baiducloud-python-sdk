"""
PipelineListView information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PipelineListView(AbstractModel):
    """
    PipelineListView
    """

    def __init__(
        self,
        id=None,
        name=None,
        state=None,
        mode=None,
        begin_timestamp=None,
        end_timestamp=None,
        dataset_id=None,
        dataset_name=None,
        created_timestamp=None,
        updated_timestamp=None,
        granule=None,
    ):
        """
        Initialize PipelineListView instance.

        :param id: 数据处理管道 ID。
        :type id: str (optional)

        :param name: 数据处理管道名称。
        :type name: str (optional)

        :param state: 执行状态为RUNNING / PAUSED / SUCCESS / FAILED / TERMINATED。
        :type state: str (optional)

        :param mode: 执行模式为CONTINUOUS / BACKFILL。
        :type mode: str (optional)

        :param begin_timestamp: mode=BACKFILL 时返回。
        :type begin_timestamp: str (optional)

        :param end_timestamp: 结束时间，使用 UTC 时间。
        :type end_timestamp: str (optional)

        :param dataset_id: 目标数据集信息。
        :type dataset_id: str (optional)

        :param dataset_name: 数据集名称。
        :type dataset_name: str (optional)

        :param created_timestamp: 创建时间，使用 UTC 时间。
        :type created_timestamp: str (optional)

        :param updated_timestamp: 最近更新时间，使用 UTC 时间。
        :type updated_timestamp: str (optional)

        :param granule: 数据粒度。SPAN 表示按调用，TRACE 表示按链路。
        :type granule: str (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.state = state
        self.mode = mode
        self.begin_timestamp = begin_timestamp
        self.end_timestamp = end_timestamp
        self.dataset_id = dataset_id
        self.dataset_name = dataset_name
        self.created_timestamp = created_timestamp
        self.updated_timestamp = updated_timestamp
        self.granule = granule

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
        if self.state is not None:
            result['state'] = self.state
        if self.mode is not None:
            result['mode'] = self.mode
        if self.begin_timestamp is not None:
            result['beginTimestamp'] = self.begin_timestamp
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.dataset_id is not None:
            result['datasetId'] = self.dataset_id
        if self.dataset_name is not None:
            result['datasetName'] = self.dataset_name
        if self.created_timestamp is not None:
            result['createdTimestamp'] = self.created_timestamp
        if self.updated_timestamp is not None:
            result['updatedTimestamp'] = self.updated_timestamp
        if self.granule is not None:
            result['granule'] = self.granule
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PipelineListView

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('beginTimestamp') is not None:
            self.begin_timestamp = m.get('beginTimestamp')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('datasetId') is not None:
            self.dataset_id = m.get('datasetId')
        if m.get('datasetName') is not None:
            self.dataset_name = m.get('datasetName')
        if m.get('createdTimestamp') is not None:
            self.created_timestamp = m.get('createdTimestamp')
        if m.get('updatedTimestamp') is not None:
            self.updated_timestamp = m.get('updatedTimestamp')
        if m.get('granule') is not None:
            self.granule = m.get('granule')
        return self
