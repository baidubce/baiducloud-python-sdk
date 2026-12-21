"""
DefBriefResp information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DefBriefResp(AbstractModel):
    """
    DefBriefResp
    """

    def __init__(
        self,
        agent_id=None,
        agent_name=None,
        description=None,
        version=None,
        harness_type=None,
        status=None,
        create_time=None,
        update_time=None,
    ):
        """
        Initialize DefBriefResp instance.

        :param agent_id: 平台分配的稳定资源 ID，ag- 前缀。
        :type agent_id: str (optional)

        :param agent_name: Agent 名称。
        :type agent_name: str (optional)

        :param description: 描述，可为空串。
        :type description: str (optional)

        :param version: 配置版本。
        :type version: int (optional)

        :param harness_type: 内核类型。
        :type harness_type: str (optional)

        :param status: Agent 状态：creating、created、failed、deleting。
        :type status: str (optional)

        :param create_time: 创建时间，RFC3339 UTC 串。零值为空串。
        :type create_time: str (optional)

        :param update_time: 更新时间，RFC3339 UTC 串。零值为空串。
        :type update_time: str (optional)
        """
        super().__init__()
        self.agent_id = agent_id
        self.agent_name = agent_name
        self.description = description
        self.version = version
        self.harness_type = harness_type
        self.status = status
        self.create_time = create_time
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
        if self.agent_id is not None:
            result['agentId'] = self.agent_id
        if self.agent_name is not None:
            result['agentName'] = self.agent_name
        if self.description is not None:
            result['description'] = self.description
        if self.version is not None:
            result['version'] = self.version
        if self.harness_type is not None:
            result['harnessType'] = self.harness_type
        if self.status is not None:
            result['status'] = self.status
        if self.create_time is not None:
            result['createTime'] = self.create_time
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
        :rtype: DefBriefResp

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')
        if m.get('agentName') is not None:
            self.agent_name = m.get('agentName')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('version') is not None:
            self.version = m.get('version')
        if m.get('harnessType') is not None:
            self.harness_type = m.get('harnessType')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')
        return self
