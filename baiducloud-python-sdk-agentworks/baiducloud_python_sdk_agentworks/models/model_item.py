"""
ModelItem information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ModelItem(AbstractModel):
    """
    ModelItem
    """

    def __init__(
        self,
        model_id=None,
        model_name=None,
        display_name=None,
        source=None,
        address=None,
        context_window=None,
        max_output=None,
        connectivity=None,
        key_hint=None,
        referenced_agent_count=None,
        editable=None,
        is_default=None,
        service_id=None,
        downstream_model_id=None,
        context_window_value=None,
        max_output_value=None,
        update_time=None,
    ):
        """
        Initialize ModelItem instance.

        :param model_id: 模型标识，写入 spec.model.modelId 的值。
        :type model_id: str (optional)

        :param model_name: 模型名称。
        :type model_name: str (optional)

        :param display_name: 展示名。
        :type display_name: str (optional)

        :param source: 来源：STARPOINT 或 CUSTOM_ENDPOINT。
        :type source: str (optional)

        :param address: 调用地址。星点模型为「平台预置」，自建模型为 baseURL。
        :type address: str (optional)

        :param context_window: 上下文窗口展示串，如 128K。
        :type context_window: str (optional)

        :param max_output: 最大输出展示串，如 16K。
        :type max_output: str (optional)

        :param connectivity: 连通性：NONE、OK、AUTH_FAILED、TIMEOUT、UNREACHABLE。
        :type connectivity: str (optional)

        :param key_hint: apiKey 末 4 位，仅自建模型返回。
        :type key_hint: str (optional)

        :param referenced_agent_count: 当前引用该模型的 Agent 数。
        :type referenced_agent_count: int (optional)

        :param editable: 是否可编辑，星点模型恒为 false。
        :type editable: bool (optional)

        :param is_default: 是否为默认模型。
        :type is_default: bool (optional)

        :param service_id: 自建模型的资源 ID（ms- 前缀），星点模型为空。
        :type service_id: str (optional)

        :param downstream_model_id: 运行期传给下游的 model 参数，仅自建模型返回。
        :type downstream_model_id: str (optional)

        :param context_window_value: 上下文窗口 token 精确值，仅自建模型返回。
        :type context_window_value: int (optional)

        :param max_output_value: 最大输出 token 精确值，仅自建模型返回。
        :type max_output_value: int (optional)

        :param update_time: 更新时间，RFC3339 UTC。
        :type update_time: str (optional)
        """
        super().__init__()
        self.model_id = model_id
        self.model_name = model_name
        self.display_name = display_name
        self.source = source
        self.address = address
        self.context_window = context_window
        self.max_output = max_output
        self.connectivity = connectivity
        self.key_hint = key_hint
        self.referenced_agent_count = referenced_agent_count
        self.editable = editable
        self.is_default = is_default
        self.service_id = service_id
        self.downstream_model_id = downstream_model_id
        self.context_window_value = context_window_value
        self.max_output_value = max_output_value
        self.update_time = update_time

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
        if self.model_id is not None:
            result['modelId'] = self.model_id
        if self.model_name is not None:
            result['modelName'] = self.model_name
        if self.display_name is not None:
            result['displayName'] = self.display_name
        if self.source is not None:
            result['source'] = self.source
        if self.address is not None:
            result['address'] = self.address
        if self.context_window is not None:
            result['contextWindow'] = self.context_window
        if self.max_output is not None:
            result['maxOutput'] = self.max_output
        if self.connectivity is not None:
            result['connectivity'] = self.connectivity
        if self.key_hint is not None:
            result['keyHint'] = self.key_hint
        if self.referenced_agent_count is not None:
            result['referencedAgentCount'] = self.referenced_agent_count
        if self.editable is not None:
            result['editable'] = self.editable
        if self.is_default is not None:
            result['isDefault'] = self.is_default
        if self.service_id is not None:
            result['serviceId'] = self.service_id
        if self.downstream_model_id is not None:
            result['downstreamModelId'] = self.downstream_model_id
        if self.context_window_value is not None:
            result['contextWindowValue'] = self.context_window_value
        if self.max_output_value is not None:
            result['maxOutputValue'] = self.max_output_value
        if self.update_time is not None:
            result['updateTime'] = self.update_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ModelItem

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('modelId') is not None:
            self.model_id = m.get('modelId')
        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')
        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('address') is not None:
            self.address = m.get('address')
        if m.get('contextWindow') is not None:
            self.context_window = m.get('contextWindow')
        if m.get('maxOutput') is not None:
            self.max_output = m.get('maxOutput')
        if m.get('connectivity') is not None:
            self.connectivity = m.get('connectivity')
        if m.get('keyHint') is not None:
            self.key_hint = m.get('keyHint')
        if m.get('referencedAgentCount') is not None:
            self.referenced_agent_count = m.get('referencedAgentCount')
        if m.get('editable') is not None:
            self.editable = m.get('editable')
        if m.get('isDefault') is not None:
            self.is_default = m.get('isDefault')
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')
        if m.get('downstreamModelId') is not None:
            self.downstream_model_id = m.get('downstreamModelId')
        if m.get('contextWindowValue') is not None:
            self.context_window_value = m.get('contextWindowValue')
        if m.get('maxOutputValue') is not None:
            self.max_output_value = m.get('maxOutputValue')
        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')
        return self
