# -*- coding: utf-8 -*-
"""
Request entity for ListFlowResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class ListFlowResponse(BceResponse):
    """
    ListFlowResponse
    """

    def __init__(
        self,
        flows=None,
        flows_created_time=None,
        flows_definition=None,
        flows_description=None,
        flows_last_modified_time=None,
        flows_name=None,
        flows_type=None,
    ):
        """
        Initialize ListFlowResponse response.

        :param flows: 工作流列表；每项包含以下字段
        :type flows: List[Dict[str, str]] (optional)

        :param flows_created_time: 工作流创建时间，ISO-8601 格式
        :type flows_created_time: str (optional)

        :param flows_definition: 工作流定义 YAML 字符串
        :type flows_definition: str (optional)

        :param flows_description: 工作流描述
        :type flows_description: str (optional)

        :param flows_last_modified_time: 工作流最后修改时间，ISO-8601 格式
        :type flows_last_modified_time: str (optional)

        :param flows_name: 工作流名称
        :type flows_name: str (optional)

        :param flows_type: 工作流类型，当前为 FDL
        :type flows_type: str (optional)
        """
        super(ListFlowResponse, self).__init__()
        self.flows = flows
        self.flows_created_time = flows_created_time
        self.flows_definition = flows_definition
        self.flows_description = flows_description
        self.flows_last_modified_time = flows_last_modified_time
        self.flows_name = flows_name
        self.flows_type = flows_type

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super(ListFlowResponse, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.flows is not None:
            result['flows'] = self.flows
        if self.flows_created_time is not None:
            result['flows[].createdTime'] = self.flows_created_time
        if self.flows_definition is not None:
            result['flows[].definition'] = self.flows_definition
        if self.flows_description is not None:
            result['flows[].description'] = self.flows_description
        if self.flows_last_modified_time is not None:
            result['flows[].lastModifiedTime'] = self.flows_last_modified_time
        if self.flows_name is not None:
            result['flows[].name'] = self.flows_name
        if self.flows_type is not None:
            result['flows[].type'] = self.flows_type
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListFlowResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('flows') is not None:
            self.flows = m.get('flows')
        if m.get('flows[].createdTime') is not None:
            self.flows_created_time = m.get('flows[].createdTime')
        if m.get('flows[].definition') is not None:
            self.flows_definition = m.get('flows[].definition')
        if m.get('flows[].description') is not None:
            self.flows_description = m.get('flows[].description')
        if m.get('flows[].lastModifiedTime') is not None:
            self.flows_last_modified_time = m.get('flows[].lastModifiedTime')
        if m.get('flows[].name') is not None:
            self.flows_name = m.get('flows[].name')
        if m.get('flows[].type') is not None:
            self.flows_type = m.get('flows[].type')
        return self
