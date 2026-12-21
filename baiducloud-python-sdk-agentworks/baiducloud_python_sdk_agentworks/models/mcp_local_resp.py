"""
McpLocalResp information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_agentworks.models.mcp_kv_resp import McpKVResp


class McpLocalResp(AbstractModel):
    """
    McpLocalResp
    """

    def __init__(self, command=None, args=None, env=None):
        """
        Initialize McpLocalResp instance.

        :param command: 启动命令。
        :type command: str (optional)

        :param args: 命令参数数组。
        :type args: List[str] (optional)

        :param env: 环境变量列表，结构见 McpKVResp。
        :type env: List[McpKVResp] (optional)
        """
        super().__init__()
        self.command = command
        self.args = args
        self.env = env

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
        if self.command is not None:
            result['command'] = self.command
        if self.args is not None:
            result['args'] = self.args
        if self.env is not None:
            result['env'] = [i.to_dict() for i in self.env]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: McpLocalResp

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('command') is not None:
            self.command = m.get('command')
        if m.get('args') is not None:
            self.args = m.get('args')
        if m.get('env') is not None:
            self.env = [McpKVResp().from_dict(i) for i in m.get('env')]
        return self
