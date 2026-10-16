# -*- coding: utf-8 -*-
"""Event source mapping request models."""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateEventSourceMappingRequest(AbstractModel):
    """Request for creating an event source mapping."""

    def __init__(self, function_name, event_source_brn, starting_position,
                 batch_size=None, enabled=None, var_type=None, cluster_id=None,
                 consumer_group_id=None, starting_position_timestamp=None,
                 workspace_id=None, user_name=None, password=None):
        super(CreateEventSourceMappingRequest, self).__init__()
        self.function_name = function_name
        self.event_source_brn = event_source_brn
        self.starting_position = starting_position
        self.batch_size = batch_size
        self.enabled = enabled
        self.var_type = var_type
        self.cluster_id = cluster_id
        self.consumer_group_id = consumer_group_id
        self.starting_position_timestamp = starting_position_timestamp
        self.workspace_id = workspace_id
        self.user_name = user_name
        self.password = password

    def to_dict(self):
        """Convert the create request to a dictionary.

        :return: Dictionary representation of the create request
        :rtype: dict
        """

        result = {}
        fields = (
            ('FunctionName', self.function_name), ('EventSourceBrn', self.event_source_brn),
            ('StartingPosition', self.starting_position), ('BatchSize', self.batch_size),
            ('Enabled', self.enabled), ('Type', self.var_type), ('ClusterID', self.cluster_id),
            ('ConsumerGroupId', self.consumer_group_id),
            ('StartingPositionTimestamp', self.starting_position_timestamp),
            ('WorkspaceID', self.workspace_id), ('UserName', self.user_name), ('Password', self.password),
        )
        for name, value in fields:
            if value is not None:
                result[name] = value
        return result

    def from_dict(self, m):
        """Populate the create request from a dictionary.

        :param m: Dictionary containing event source mapping request data
        :type m: dict
        :return: This request instance populated from the dictionary
        :rtype: CreateEventSourceMappingRequest
        """

        m = m or {}
        self.function_name = m.get('FunctionName')
        self.event_source_brn = m.get('EventSourceBrn')
        self.starting_position = m.get('StartingPosition')
        self.batch_size = m.get('BatchSize')
        self.enabled = m.get('Enabled')
        self.var_type = m.get('Type')
        self.cluster_id = m.get('ClusterID')
        self.consumer_group_id = m.get('ConsumerGroupId')
        self.starting_position_timestamp = m.get('StartingPositionTimestamp')
        self.workspace_id = m.get('WorkspaceID')
        self.user_name = m.get('UserName')
        self.password = m.get('Password')
        return self


class GetEventSourceMappingRequest(AbstractModel):
    """Request for getting an event source mapping by UUID."""

    def __init__(self, uuid):
        super(GetEventSourceMappingRequest, self).__init__()
        self.uuid = uuid


class ListEventSourceMappingsRequest(AbstractModel):
    """Request for listing event source mappings."""

    def __init__(self, function_name=None, marker=None, max_items=None):
        super(ListEventSourceMappingsRequest, self).__init__()
        self.function_name = function_name
        self.marker = marker
        self.max_items = max_items


class UpdateEventSourceMappingRequest(CreateEventSourceMappingRequest):
    """Request for updating an event source mapping by UUID."""

    def __init__(self, uuid, function_name=None, event_source_brn=None, starting_position=None,
                 batch_size=None, enabled=None, var_type=None, cluster_id=None,
                 consumer_group_id=None, starting_position_timestamp=None,
                 workspace_id=None, user_name=None, password=None):
        super(UpdateEventSourceMappingRequest, self).__init__(
            function_name, event_source_brn, starting_position, batch_size, enabled,
            var_type, cluster_id, consumer_group_id, starting_position_timestamp,
            workspace_id, user_name, password)
        self.uuid = uuid


class DeleteEventSourceMappingRequest(AbstractModel):
    """Request for deleting an event source mapping by UUID."""

    def __init__(self, uuid):
        super(DeleteEventSourceMappingRequest, self).__init__()
        self.uuid = uuid
