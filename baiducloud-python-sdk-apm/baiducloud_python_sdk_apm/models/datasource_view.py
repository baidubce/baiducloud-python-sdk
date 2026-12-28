"""
DatasourceView information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.log_store_view import LogStoreView

from baiducloud_python_sdk_apm.models.trace_field import TraceField


class DatasourceView(AbstractModel):
    """
    DatasourceView
    """

    def __init__(self, type=None, log_store=None, fields=None):
        """
        Initialize DatasourceView instance.

        :param type: type attribute
        :type type: str (optional)

        :param log_store: log_store attribute
        :type log_store: LogStoreView (optional)

        :param fields: 可用作span粒度筛选的字段列表。
        :type fields: List[TraceField] (optional)
        """
        super().__init__()
        self.type = type
        self.log_store = log_store
        self.fields = fields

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
        if self.type is not None:
            result['type'] = self.type
        if self.log_store is not None:
            result['logStore'] = self.log_store.to_dict()
        if self.fields is not None:
            result['fields'] = [i.to_dict() for i in self.fields]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DatasourceView

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('logStore') is not None:
            self.log_store = LogStoreView().from_dict(m.get('logStore'))
        if m.get('fields') is not None:
            self.fields = [TraceField().from_dict(i) for i in m.get('fields')]
        return self
