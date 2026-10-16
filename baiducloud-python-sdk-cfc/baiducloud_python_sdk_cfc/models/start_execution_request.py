# -*- coding: utf-8 -*-
"""
Request entity for StartExecutionRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class StartExecutionRequest(AbstractModel):
    """
    Request entity for StartExecutionRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, flow_name, input, execution_name=None):
        """
        Initialize StartExecutionRequest request entity.

        :param flow_name: 工作流名称
        :type flow_name: str (required)

        :param execution_name: 执行工作流的名称
        :type execution_name: str (optional)

        :param input: 输入数据
        :type input: str (required)
        """
        super(StartExecutionRequest, self).__init__()
        self.flow_name = flow_name
        self.execution_name = execution_name
        self.input = input

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super(StartExecutionRequest, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.flow_name is not None:
            result['flowName'] = self.flow_name
        if self.execution_name is not None:
            result['executionName'] = self.execution_name
        if self.input is not None:
            result['input'] = self.input
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: StartExecutionRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('flowName') is not None:
            self.flow_name = m.get('flowName')
        if m.get('executionName') is not None:
            self.execution_name = m.get('executionName')
        if m.get('input') is not None:
            self.input = m.get('input')
        return self
