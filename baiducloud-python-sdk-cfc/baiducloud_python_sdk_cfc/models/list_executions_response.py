# -*- coding: utf-8 -*-
"""
Request entity for ListExecutionsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class ListExecutionsResponse(BceResponse):
    """
    ListExecutionsResponse
    """

    def __init__(
        self,
        executions=None,
        executions_output=None,
        executions_input=None,
        executions_started_time=None,
        executions_stopped_time=None,
        executions_flow_name=None,
        executions_name=None,
        executions_status=None,
        executions_flow_definition=None,
        total=None,
    ):
        """
        Initialize ListExecutionsResponse response.

        :param executions: 执行列表；每项包含以下字段
        :type executions: List[Dict[str, str]] (optional)

        :param executions_output: 执行输出信息
        :type executions_output: str (optional)

        :param executions_input: 执行输入数据
        :type executions_input: str (optional)

        :param executions_started_time: executions_started_time field
        :type executions_started_time: object (optional)

        :param executions_stopped_time: executions_stopped_time field
        :type executions_stopped_time: object (optional)

        :param executions_flow_name: 所属工作流名称
        :type executions_flow_name: str (optional)

        :param executions_name: 执行名称
        :type executions_name: str (optional)

        :param executions_status: 执行状态：Fail、Succeed、Running、Stopped 或 Timeout
        :type executions_status: str (optional)

        :param executions_flow_definition: 执行时使用的工作流定义 YAML 字符串
        :type executions_flow_definition: str (optional)

        :param total: total field
        :type total: object (optional)
        """
        super(ListExecutionsResponse, self).__init__()
        self.executions = executions
        self.executions_output = executions_output
        self.executions_input = executions_input
        self.executions_started_time = executions_started_time
        self.executions_stopped_time = executions_stopped_time
        self.executions_flow_name = executions_flow_name
        self.executions_name = executions_name
        self.executions_status = executions_status
        self.executions_flow_definition = executions_flow_definition
        self.total = total

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super(ListExecutionsResponse, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.executions is not None:
            result['executions'] = self.executions
        if self.executions_output is not None:
            result['executions[].output'] = self.executions_output
        if self.executions_input is not None:
            result['executions[].input'] = self.executions_input
        if self.executions_started_time is not None:
            result['executions[].startedTime'] = self.executions_started_time
        if self.executions_stopped_time is not None:
            result['executions[].stoppedTime'] = self.executions_stopped_time
        if self.executions_flow_name is not None:
            result['executions[].flowName'] = self.executions_flow_name
        if self.executions_name is not None:
            result['executions[].name'] = self.executions_name
        if self.executions_status is not None:
            result['executions[].status'] = self.executions_status
        if self.executions_flow_definition is not None:
            result['executions[].flowDefinition'] = self.executions_flow_definition
        if self.total is not None:
            result['total'] = self.total
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListExecutionsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('executions') is not None:
            self.executions = m.get('executions')
        if m.get('executions[].output') is not None:
            self.executions_output = m.get('executions[].output')
        if m.get('executions[].input') is not None:
            self.executions_input = m.get('executions[].input')
        if m.get('executions[].startedTime') is not None:
            self.executions_started_time = m.get('executions[].startedTime')
        if m.get('executions[].stoppedTime') is not None:
            self.executions_stopped_time = m.get('executions[].stoppedTime')
        if m.get('executions[].flowName') is not None:
            self.executions_flow_name = m.get('executions[].flowName')
        if m.get('executions[].name') is not None:
            self.executions_name = m.get('executions[].name')
        if m.get('executions[].status') is not None:
            self.executions_status = m.get('executions[].status')
        if m.get('executions[].flowDefinition') is not None:
            self.executions_flow_definition = m.get('executions[].flowDefinition')
        if m.get('total') is not None:
            self.total = m.get('total')
        return self
