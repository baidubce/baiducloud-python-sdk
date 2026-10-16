# -*- coding: utf-8 -*-
"""Event source mapping model."""

from baiducloud_python_sdk_core.bce_response import BceResponse


class EventSourceMapping(BceResponse):
    """A mapping from a message source to a CFC function."""

    def __init__(self, uuid=None, batch_size=None, enabled=None, function_brn=None,
                 function_arn=None, event_source_brn=None, event_source_arn=None,
                 var_type=None, function_name=None, starting_position=None,
                 starting_position_timestamp=None, state=None,
                 state_transition_reason=None, last_processing_result=None,
                 last_modified=None, workspace_id=None, cluster_id=None,
                 consumer_group_id=None, auth_mode=None):
        super(EventSourceMapping, self).__init__()
        self.uuid = uuid
        self.batch_size = batch_size
        self.enabled = enabled
        self.function_brn = function_brn
        self.function_arn = function_arn
        self.event_source_brn = event_source_brn
        self.event_source_arn = event_source_arn
        self.var_type = var_type
        self.function_name = function_name
        self.starting_position = starting_position
        self.starting_position_timestamp = starting_position_timestamp
        self.state = state
        self.state_transition_reason = state_transition_reason
        self.last_processing_result = last_processing_result
        self.last_modified = last_modified
        self.workspace_id = workspace_id
        self.cluster_id = cluster_id
        self.consumer_group_id = consumer_group_id
        self.auth_mode = auth_mode

    def to_dict(self):
        """Convert the event source mapping to a dictionary.

        :return: Dictionary representation of the event source mapping
        :rtype: dict
        """

        result = {}
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        fields = (
            ('UUID', self.uuid), ('BatchSize', self.batch_size), ('Enabled', self.enabled),
            ('FunctionBrn', self.function_brn), ('FunctionArn', self.function_arn),
            ('EventSourceBrn', self.event_source_brn), ('EventSourceArn', self.event_source_arn),
            ('Type', self.var_type), ('FunctionName', self.function_name),
            ('StartingPosition', self.starting_position),
            ('StartingPositionTimestamp', self.starting_position_timestamp),
            ('State', self.state), ('StateTransitionReason', self.state_transition_reason),
            ('LastProcessingResult', self.last_processing_result), ('LastModified', self.last_modified),
            ('WorkspaceID', self.workspace_id), ('clusterID', self.cluster_id),
            ('ConsumerGroupId', self.consumer_group_id), ('AuthMode', self.auth_mode),
        )
        for name, value in fields:
            if value is not None:
                result[name] = value
        return result

    def from_dict(self, m):
        """Populate the event source mapping from a dictionary.

        :param m: Dictionary containing event source mapping data
        :type m: dict
        :return: This mapping instance populated from the dictionary
        :rtype: EventSourceMapping
        """

        m = m or {}
        self.uuid = m.get('UUID')
        self.batch_size = m.get('BatchSize')
        self.enabled = m.get('Enabled')
        self.function_brn = m.get('FunctionBrn')
        self.function_arn = m.get('FunctionArn')
        self.event_source_brn = m.get('EventSourceBrn')
        self.event_source_arn = m.get('EventSourceArn')
        self.var_type = m.get('Type')
        self.function_name = m.get('FunctionName')
        self.starting_position = m.get('StartingPosition')
        self.starting_position_timestamp = m.get('StartingPositionTimestamp')
        self.state = m.get('State')
        self.state_transition_reason = m.get('StateTransitionReason')
        self.last_processing_result = m.get('LastProcessingResult')
        self.last_modified = m.get('LastModified')
        self.workspace_id = m.get('WorkspaceID')
        self.cluster_id = m.get('clusterID')
        self.consumer_group_id = m.get('ConsumerGroupId')
        self.auth_mode = m.get('AuthMode')
        return self
