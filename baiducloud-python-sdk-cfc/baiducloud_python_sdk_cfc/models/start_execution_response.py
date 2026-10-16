# -*- coding: utf-8 -*-
"""
Request entity for StartExecutionResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class StartExecutionResponse(BceResponse):
    """
    StartExecutionResponse
    """

    def __init__(
        self,
        input=None,
        output=None,
        started_time=None,
        stopped_time=None,
        flow_name=None,
        name=None,
        status=None,
        flow_definition=None,
    ):
        """
        Initialize StartExecutionResponse response.

        :param input: 执行的输入数据
        :type input: str (optional)

        :param output: 执行的输出信息，若还未执行完则为空字符串
        :type output: str (optional)

        :param started_time: 执行的开始时间戳
        :type started_time: int (optional)

        :param stopped_time: 执行的结束时间戳，若未执行完则为0
        :type stopped_time: int (optional)

        :param flow_name: 执行所属的工作流的名称
        :type flow_name: str (optional)

        :param name: 执行的名称
        :type name: str (optional)

        :param status: 执行的状态，可能的值有Fail/Succeed/Running/Stopped/Timeout
        :type status: str (optional)

        :param flow_definition: 执行的工作流的定义
        :type flow_definition: str (optional)
        """
        super(StartExecutionResponse, self).__init__()
        self.input = input
        self.output = output
        self.started_time = started_time
        self.stopped_time = stopped_time
        self.flow_name = flow_name
        self.name = name
        self.status = status
        self.flow_definition = flow_definition

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super(StartExecutionResponse, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.input is not None:
            result['input'] = self.input
        if self.output is not None:
            result['output'] = self.output
        if self.started_time is not None:
            result['startedTime'] = self.started_time
        if self.stopped_time is not None:
            result['stoppedTime'] = self.stopped_time
        if self.flow_name is not None:
            result['flowName'] = self.flow_name
        if self.name is not None:
            result['name'] = self.name
        if self.status is not None:
            result['status'] = self.status
        if self.flow_definition is not None:
            result['flowDefinition'] = self.flow_definition
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: StartExecutionResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('input') is not None:
            self.input = m.get('input')
        if m.get('output') is not None:
            self.output = m.get('output')
        if m.get('startedTime') is not None:
            self.started_time = m.get('startedTime')
        if m.get('stoppedTime') is not None:
            self.stopped_time = m.get('stoppedTime')
        if m.get('flowName') is not None:
            self.flow_name = m.get('flowName')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('flowDefinition') is not None:
            self.flow_definition = m.get('flowDefinition')
        return self
