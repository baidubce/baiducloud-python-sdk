"""
CreatePipelineReq information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.mapping import Mapping


class CreatePipelineReq(AbstractModel):
    """
    CreatePipelineReq
    """

    def __init__(
        self,
        name=None,
        granule=None,
        service_names=None,
        query=None,
        mode=None,
        begin_timestamp=None,
        end_timestamp=None,
        column_mapping=None,
    ):
        """
        Initialize CreatePipelineReq instance.

        :param name: 数据处理管道名称。
        :type name: str (optional)

        :param granule: 过滤粒度，必填 SPAN 粒度为trace中任意span命中则命中 TRACE 粒度为trace需要命中。
        :type granule: str (optional)

        :param service_names: 按应用名称过滤，选填，留空表示全部应用。
        :type service_names: List[str] (optional)

        :param query: 按 BLS 检索语法过滤，选填，留空表示不过滤。
        :type query: str (optional)

        :param mode: 执行模式，必填，可选项为 CONTINUOUS - 持续执行 BACKFILL - 历史回溯。
        :type mode: str (optional)

        :param begin_timestamp: mode=BACKFILL 时必填，UTC 时间。
        :type begin_timestamp: str (optional)

        :param end_timestamp: mode=BACKFILL 时必填，UTC 时间。
        :type end_timestamp: str (optional)

        :param column_mapping: column_mapping attribute
        :type column_mapping: Mapping (optional)
        """
        super().__init__()
        self.name = name
        self.granule = granule
        self.service_names = service_names
        self.query = query
        self.mode = mode
        self.begin_timestamp = begin_timestamp
        self.end_timestamp = end_timestamp
        self.column_mapping = column_mapping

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
        if self.name is not None:
            result['name'] = self.name
        if self.granule is not None:
            result['granule'] = self.granule
        if self.service_names is not None:
            result['serviceNames'] = self.service_names
        if self.query is not None:
            result['query'] = self.query
        if self.mode is not None:
            result['mode'] = self.mode
        if self.begin_timestamp is not None:
            result['beginTimestamp'] = self.begin_timestamp
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.column_mapping is not None:
            result['columnMapping'] = self.column_mapping.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreatePipelineReq

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('granule') is not None:
            self.granule = m.get('granule')
        if m.get('serviceNames') is not None:
            self.service_names = m.get('serviceNames')
        if m.get('query') is not None:
            self.query = m.get('query')
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('beginTimestamp') is not None:
            self.begin_timestamp = m.get('beginTimestamp')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('columnMapping') is not None:
            self.column_mapping = Mapping().from_dict(m.get('columnMapping'))
        return self
