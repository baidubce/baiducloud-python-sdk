"""
EvalResultMetadata information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.eval_result_data_source import EvalResultDataSource


class EvalResultMetadata(AbstractModel):
    """
    EvalResultMetadata
    """

    def __init__(
        self,
        session_id=None,
        trace_id=None,
        dataset_record_id=None,
        service=None,
        data_source=None,
        data_timestamp=None,
    ):
        """
        Initialize EvalResultMetadata instance.

        :param session_id: 目标会话ID。
        :type session_id: str (optional)

        :param trace_id: 目标链路ID。
        :type trace_id: str (optional)

        :param dataset_record_id: 数据集记录ID，数据来源为数据集时返回被评估的记录ID，其他来源为空。
        :type dataset_record_id: str (optional)

        :param service: 评估对象，即被评估的应用名。
        :type service: str (optional)

        :param data_source: data_source attribute
        :type data_source: EvalResultDataSource (optional)

        :param data_timestamp: 被评估数据自身的时间，单位为毫秒时间戳。
        :type data_timestamp: int (optional)
        """
        super().__init__()
        self.session_id = session_id
        self.trace_id = trace_id
        self.dataset_record_id = dataset_record_id
        self.service = service
        self.data_source = data_source
        self.data_timestamp = data_timestamp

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
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        if self.trace_id is not None:
            result['traceId'] = self.trace_id
        if self.dataset_record_id is not None:
            result['datasetRecordId'] = self.dataset_record_id
        if self.service is not None:
            result['service'] = self.service
        if self.data_source is not None:
            result['dataSource'] = self.data_source.to_dict()
        if self.data_timestamp is not None:
            result['dataTimestamp'] = self.data_timestamp
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalResultMetadata

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')
        if m.get('datasetRecordId') is not None:
            self.dataset_record_id = m.get('datasetRecordId')
        if m.get('service') is not None:
            self.service = m.get('service')
        if m.get('dataSource') is not None:
            self.data_source = EvalResultDataSource().from_dict(m.get('dataSource'))
        if m.get('dataTimestamp') is not None:
            self.data_timestamp = m.get('dataTimestamp')
        return self
