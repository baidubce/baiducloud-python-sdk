# -*- coding: utf-8 -*-
"""
Request entity for DescribeFlowResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class DescribeFlowResponse(BceResponse):
    """
    DescribeFlowResponse
    """

    def __init__(
        self,
        name=None,
        workspace_id=None,
        type=None,
        definition=None,
        created_at=None,
        updated_at=None,
        description=None,
    ):
        """
        Initialize DescribeFlowResponse response.

        :param name: 工作流名称
        :type name: str (optional)

        :param workspace_id: 工作空间id
        :type workspace_id: str (optional)

        :param type: 类型，当前为固定值\"FDL\"
        :type type: str (optional)

        :param definition: 工作流的YAML定义
        :type definition: str (optional)

        :param created_at: created_at field
        :type created_at: str (optional)

        :param updated_at: updated_at field
        :type updated_at: str (optional)

        :param description: 工作流描述
        :type description: str (optional)
        """
        super(DescribeFlowResponse, self).__init__()
        self.name = name
        self.workspace_id = workspace_id
        self.type = type
        self.definition = definition
        self.created_at = created_at
        self.updated_at = updated_at
        self.description = description

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super(DescribeFlowResponse, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.name is not None:
            result['name'] = self.name
        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id
        if self.type is not None:
            result['type'] = self.type
        if self.definition is not None:
            result['definition'] = self.definition
        if self.created_at is not None:
            result['created_at'] = self.created_at
        if self.updated_at is not None:
            result['updated_at'] = self.updated_at
        if self.description is not None:
            result['description'] = self.description
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeFlowResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('definition') is not None:
            self.definition = m.get('definition')
        if m.get('created_at') is not None:
            self.created_at = m.get('created_at')
        if m.get('updated_at') is not None:
            self.updated_at = m.get('updated_at')
        if m.get('description') is not None:
            self.description = m.get('description')
        return self
