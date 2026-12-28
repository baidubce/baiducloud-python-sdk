"""
Example for apm client.
"""

import copy
import logging

from baiducloud_python_sdk_core import utils, bce_base_client
from baiducloud_python_sdk_core.bce_base_client import BceBaseClient
from baiducloud_python_sdk_core.http import bce_http_client
from baiducloud_python_sdk_core.http import handler
from baiducloud_python_sdk_core.http import http_methods
from baiducloud_python_sdk_apm.api.skill_upload import skill_upload
from baiducloud_python_sdk_apm.models.add_annotation_queue_items_response import AddAnnotationQueueItemsResponse
from baiducloud_python_sdk_apm.models.apm_create_alarm_policy_response import ApmCreateAlarmPolicyResponse
from baiducloud_python_sdk_apm.models.apm_delete_alarm_policy_response import ApmDeleteAlarmPolicyResponse
from baiducloud_python_sdk_apm.models.apm_describe_alarm_response import ApmDescribeAlarmResponse
from baiducloud_python_sdk_apm.models.apm_describe_alarm_metrics_response import ApmDescribeAlarmMetricsResponse
from baiducloud_python_sdk_apm.models.apm_describe_alarm_policies_response import ApmDescribeAlarmPoliciesResponse
from baiducloud_python_sdk_apm.models.apm_describe_alarm_policy_response import ApmDescribeAlarmPolicyResponse
from baiducloud_python_sdk_apm.models.apm_describe_alarms_response import ApmDescribeAlarmsResponse
from baiducloud_python_sdk_apm.models.apm_export_alarm_policies_response import ApmExportAlarmPoliciesResponse
from baiducloud_python_sdk_apm.models.apm_update_alarm_policy_response import ApmUpdateAlarmPolicyResponse
from baiducloud_python_sdk_apm.models.apm_update_alarm_policy_action_response import ApmUpdateAlarmPolicyActionResponse
from baiducloud_python_sdk_apm.models.apm_update_alarm_policy_state_response import ApmUpdateAlarmPolicyStateResponse
from baiducloud_python_sdk_apm.models.bind_service_tag_response import BindServiceTagResponse
from baiducloud_python_sdk_apm.models.compare_experiment_results_response import CompareExperimentResultsResponse
from baiducloud_python_sdk_apm.models.copy_dataset_records_response import CopyDatasetRecordsResponse
from baiducloud_python_sdk_apm.models.create_agent_api_response import CreateAgentApiResponse
from baiducloud_python_sdk_apm.models.create_annotation_queue_response import CreateAnnotationQueueResponse
from baiducloud_python_sdk_apm.models.create_dataset_response import CreateDatasetResponse
from baiducloud_python_sdk_apm.models.create_dataset_records_response import CreateDatasetRecordsResponse
from baiducloud_python_sdk_apm.models.create_evaluation_llm_api_response import CreateEvaluationLLMApiResponse
from baiducloud_python_sdk_apm.models.create_evaluation_run_response import CreateEvaluationRunResponse
from baiducloud_python_sdk_apm.models.create_evaluation_strategy_response import CreateEvaluationStrategyResponse
from baiducloud_python_sdk_apm.models.create_evaluator_response import CreateEvaluatorResponse
from baiducloud_python_sdk_apm.models.create_experiment_run_response import CreateExperimentRunResponse
from baiducloud_python_sdk_apm.models.create_experiment_strategy_response import CreateExperimentStrategyResponse
from baiducloud_python_sdk_apm.models.create_score_config_response import CreateScoreConfigResponse
from baiducloud_python_sdk_apm.models.create_skill_response import CreateSkillResponse
from baiducloud_python_sdk_apm.models.delete_agent_api_response import DeleteAgentApiResponse
from baiducloud_python_sdk_apm.models.delete_annotation_queue_response import DeleteAnnotationQueueResponse
from baiducloud_python_sdk_apm.models.delete_annotation_queue_items_response import DeleteAnnotationQueueItemsResponse
from baiducloud_python_sdk_apm.models.delete_dataset_response import DeleteDatasetResponse
from baiducloud_python_sdk_apm.models.delete_dataset_records_response import DeleteDatasetRecordsResponse
from baiducloud_python_sdk_apm.models.delete_evaluation_llm_api_response import DeleteEvaluationLLMApiResponse
from baiducloud_python_sdk_apm.models.delete_evaluation_strategy_response import DeleteEvaluationStrategyResponse
from baiducloud_python_sdk_apm.models.delete_evaluator_response import DeleteEvaluatorResponse
from baiducloud_python_sdk_apm.models.delete_experiment_runs_response import DeleteExperimentRunsResponse
from baiducloud_python_sdk_apm.models.delete_experiment_strategy_response import DeleteExperimentStrategyResponse
from baiducloud_python_sdk_apm.models.delete_pipelines_response import DeletePipelinesResponse
from baiducloud_python_sdk_apm.models.delete_services_response import DeleteServicesResponse
from baiducloud_python_sdk_apm.models.delete_skill_response import DeleteSkillResponse
from baiducloud_python_sdk_apm.models.describe_agent_api_response import DescribeAgentApiResponse
from baiducloud_python_sdk_apm.models.describe_agent_apis_response import DescribeAgentApisResponse
from baiducloud_python_sdk_apm.models.describe_agent_metric_data_response import DescribeAgentMetricDataResponse
from baiducloud_python_sdk_apm.models.describe_annotation_response import DescribeAnnotationResponse
from baiducloud_python_sdk_apm.models.describe_annotation_queue_response import DescribeAnnotationQueueResponse
from baiducloud_python_sdk_apm.models.describe_annotation_queue_annotators_response import (
    DescribeAnnotationQueueAnnotatorsResponse,
)
from baiducloud_python_sdk_apm.models.describe_annotation_queue_items_response import (
    DescribeAnnotationQueueItemsResponse,
)
from baiducloud_python_sdk_apm.models.describe_annotation_queues_response import DescribeAnnotationQueuesResponse
from baiducloud_python_sdk_apm.models.describe_dataset_response import DescribeDatasetResponse
from baiducloud_python_sdk_apm.models.describe_dataset_records_response import DescribeDatasetRecordsResponse
from baiducloud_python_sdk_apm.models.describe_datasets_response import DescribeDatasetsResponse
from baiducloud_python_sdk_apm.models.describe_datasource_schemas_response import DescribeDatasourceSchemasResponse
from baiducloud_python_sdk_apm.models.describe_db_statement_response import DescribeDbStatementResponse
from baiducloud_python_sdk_apm.models.describe_default_config_response import DescribeDefaultConfigResponse
from baiducloud_python_sdk_apm.models.describe_dimension_values_response import DescribeDimensionValuesResponse
from baiducloud_python_sdk_apm.models.describe_env_response import DescribeEnvResponse
from baiducloud_python_sdk_apm.models.describe_evaluation_llm_api_response import DescribeEvaluationLLMApiResponse
from baiducloud_python_sdk_apm.models.describe_evaluation_llm_apis_response import DescribeEvaluationLLMApisResponse
from baiducloud_python_sdk_apm.models.describe_evaluation_result_response import DescribeEvaluationResultResponse
from baiducloud_python_sdk_apm.models.describe_evaluation_result_groups_response import (
    DescribeEvaluationResultGroupsResponse,
)
from baiducloud_python_sdk_apm.models.describe_evaluation_results_response import DescribeEvaluationResultsResponse
from baiducloud_python_sdk_apm.models.describe_evaluation_run_response import DescribeEvaluationRunResponse
from baiducloud_python_sdk_apm.models.describe_evaluation_run_overview_response import (
    DescribeEvaluationRunOverviewResponse,
)
from baiducloud_python_sdk_apm.models.describe_evaluation_runs_response import DescribeEvaluationRunsResponse
from baiducloud_python_sdk_apm.models.describe_evaluation_strategies_response import (
    DescribeEvaluationStrategiesResponse,
)
from baiducloud_python_sdk_apm.models.describe_evaluation_strategy_response import DescribeEvaluationStrategyResponse
from baiducloud_python_sdk_apm.models.describe_evaluator_response import DescribeEvaluatorResponse
from baiducloud_python_sdk_apm.models.describe_evaluator_tags_response import DescribeEvaluatorTagsResponse
from baiducloud_python_sdk_apm.models.describe_evaluators_response import DescribeEvaluatorsResponse
from baiducloud_python_sdk_apm.models.describe_exceptions_response import DescribeExceptionsResponse
from baiducloud_python_sdk_apm.models.describe_experiment_results_response import DescribeExperimentResultsResponse
from baiducloud_python_sdk_apm.models.describe_experiment_results_statistics_response import (
    DescribeExperimentResultsStatisticsResponse,
)
from baiducloud_python_sdk_apm.models.describe_experiment_run_response import DescribeExperimentRunResponse
from baiducloud_python_sdk_apm.models.describe_experiment_runs_response import DescribeExperimentRunsResponse
from baiducloud_python_sdk_apm.models.describe_experiment_strategies_response import (
    DescribeExperimentStrategiesResponse,
)
from baiducloud_python_sdk_apm.models.describe_experiment_strategy_response import DescribeExperimentStrategyResponse
from baiducloud_python_sdk_apm.models.describe_experiment_strategy_statistics_response import (
    DescribeExperimentStrategyStatisticsResponse,
)
from baiducloud_python_sdk_apm.models.describe_llm_dimension_values_response import DescribeLLMDimensionValuesResponse
from baiducloud_python_sdk_apm.models.describe_llm_metric_data_response import DescribeLLMMetricDataResponse
from baiducloud_python_sdk_apm.models.describe_llm_services_response import DescribeLLMServicesResponse
from baiducloud_python_sdk_apm.models.describe_llm_session_response import DescribeLLMSessionResponse
from baiducloud_python_sdk_apm.models.describe_llm_session_traces_response import DescribeLLMSessionTracesResponse
from baiducloud_python_sdk_apm.models.describe_llm_sessions_response import DescribeLLMSessionsResponse
from baiducloud_python_sdk_apm.models.describe_llm_sessions_statistics_response import (
    DescribeLLMSessionsStatisticsResponse,
)
from baiducloud_python_sdk_apm.models.describe_llm_spans_response import DescribeLLMSpansResponse
from baiducloud_python_sdk_apm.models.describe_llm_trace_response import DescribeLLMTraceResponse
from baiducloud_python_sdk_apm.models.describe_llm_traces_response import DescribeLLMTracesResponse
from baiducloud_python_sdk_apm.models.describe_llm_traces_statistics_response import (
    DescribeLLMTracesStatisticsResponse,
)
from baiducloud_python_sdk_apm.models.describe_llm_users_response import DescribeLLMUsersResponse
from baiducloud_python_sdk_apm.models.describe_metric_data_response import DescribeMetricDataResponse
from baiducloud_python_sdk_apm.models.describe_pipeline_response import DescribePipelineResponse
from baiducloud_python_sdk_apm.models.describe_pipeline_stat_response import DescribePipelineStatResponse
from baiducloud_python_sdk_apm.models.describe_pipelines_response import DescribePipelinesResponse
from baiducloud_python_sdk_apm.models.describe_retention_limit_response import DescribeRetentionLimitResponse
from baiducloud_python_sdk_apm.models.describe_score_config_response import DescribeScoreConfigResponse
from baiducloud_python_sdk_apm.models.describe_score_configs_response import DescribeScoreConfigsResponse
from baiducloud_python_sdk_apm.models.describe_service_config_response import DescribeServiceConfigResponse
from baiducloud_python_sdk_apm.models.describe_services_metrics_response import DescribeServicesMetricsResponse
from baiducloud_python_sdk_apm.models.describe_services_names_response import DescribeServicesNamesResponse
from baiducloud_python_sdk_apm.models.describe_skill_response import DescribeSkillResponse
from baiducloud_python_sdk_apm.models.describe_skills_response import DescribeSkillsResponse
from baiducloud_python_sdk_apm.models.describe_span_field_values_response import DescribeSpanFieldValuesResponse
from baiducloud_python_sdk_apm.models.describe_spans_response import DescribeSpansResponse
from baiducloud_python_sdk_apm.models.describe_topology_response import DescribeTopologyResponse
from baiducloud_python_sdk_apm.models.describe_trace_response import DescribeTraceResponse
from baiducloud_python_sdk_apm.models.describe_trace_metric_data_response import DescribeTraceMetricDataResponse
from baiducloud_python_sdk_apm.models.describe_trajectories_response import DescribeTrajectoriesResponse
from baiducloud_python_sdk_apm.models.describe_trajectory_response import DescribeTrajectoryResponse
from baiducloud_python_sdk_apm.models.describe_trajectory_pipeline_response import DescribeTrajectoryPipelineResponse
from baiducloud_python_sdk_apm.models.export_annotation_queue_items_response import ExportAnnotationQueueItemsResponse
from baiducloud_python_sdk_apm.models.export_compare_experiment_results_response import (
    ExportCompareExperimentResultsResponse,
)
from baiducloud_python_sdk_apm.models.export_dataset_records_response import ExportDatasetRecordsResponse
from baiducloud_python_sdk_apm.models.export_experiment_results_response import ExportExperimentResultsResponse
from baiducloud_python_sdk_apm.models.export_trajectories_response import ExportTrajectoriesResponse
from baiducloud_python_sdk_apm.models.preview_dataset_records_response import PreviewDatasetRecordsResponse
from baiducloud_python_sdk_apm.models.save_annotation_response import SaveAnnotationResponse
from baiducloud_python_sdk_apm.models.update_agent_api_response import UpdateAgentApiResponse
from baiducloud_python_sdk_apm.models.update_annotation_queue_response import UpdateAnnotationQueueResponse
from baiducloud_python_sdk_apm.models.update_dataset_response import UpdateDatasetResponse
from baiducloud_python_sdk_apm.models.update_dataset_records_response import UpdateDatasetRecordsResponse
from baiducloud_python_sdk_apm.models.update_evaluation_llm_api_response import UpdateEvaluationLLMApiResponse
from baiducloud_python_sdk_apm.models.update_evaluation_run_status_response import UpdateEvaluationRunStatusResponse
from baiducloud_python_sdk_apm.models.update_evaluation_strategy_response import UpdateEvaluationStrategyResponse
from baiducloud_python_sdk_apm.models.update_evaluator_response import UpdateEvaluatorResponse
from baiducloud_python_sdk_apm.models.update_experiment_run_response import UpdateExperimentRunResponse
from baiducloud_python_sdk_apm.models.update_experiment_run_statistics_delta_response import (
    UpdateExperimentRunStatisticsDeltaResponse,
)
from baiducloud_python_sdk_apm.models.update_experiment_strategy_response import UpdateExperimentStrategyResponse
from baiducloud_python_sdk_apm.models.update_pipeline_state_response import UpdatePipelineStateResponse
from baiducloud_python_sdk_apm.models.update_score_config_response import UpdateScoreConfigResponse
from baiducloud_python_sdk_apm.models.update_service_config_response import UpdateServiceConfigResponse
from baiducloud_python_sdk_apm.models.update_skill_response import UpdateSkillResponse
from baiducloud_python_sdk_apm.models.update_trajectory_pipeline_state_response import (
    UpdateTrajectoryPipelineStateResponse,
)
from baiducloud_python_sdk_apm.models.validate_evaluation_llm_api_response import ValidateEvaluationLLMApiResponse

_logger = logging.getLogger(__name__)


class ApmClient(BceBaseClient):
    """
    apm base sdk client
    """

    CONSTANT_V1 = b'v1'

    CONSTANT_APM = b'apm'

    CONSTANT_QUERY = b'query'

    CONSTANT_ALARM = b'alarm'

    def __init__(self, config=None):
        """
        Initialize the apm client.

        :param config: Client configuration
        :type config: baidubce.BceClientConfiguration
        """
        bce_base_client.BceBaseClient.__init__(self, config)

    def add_annotation_queue_items(self, request, config=None):
        """
        add_annotation_queue_items

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing AddAnnotationQueueItemsResponse data
        :rtype: AddAnnotationQueueItemsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'AddAnnotationQueueItems'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=AddAnnotationQueueItemsResponse,
        )

    def apm_create_alarm_policy(self, request, config=None):
        """
        apm_create_alarm_policy

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ApmCreateAlarmPolicyResponse data
        :rtype: ApmCreateAlarmPolicyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CreateAlarmPolicy'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ApmCreateAlarmPolicyResponse,
        )

    def apm_delete_alarm_policy(self, request, config=None):
        """
        apm_delete_alarm_policy

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ApmDeleteAlarmPolicyResponse data
        :rtype: ApmDeleteAlarmPolicyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteAlarmPolicy'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ApmDeleteAlarmPolicyResponse,
        )

    def apm_describe_alarm(self, request, config=None):
        """
        apm_describe_alarm

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ApmDescribeAlarmResponse data
        :rtype: ApmDescribeAlarmResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_ALARM)
        headers = None
        params = {}
        params['action'] = 'DescribeAlarm'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ApmDescribeAlarmResponse,
        )

    def apm_describe_alarm_metrics(self, request, config=None):
        """
        apm_describe_alarm_metrics

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ApmDescribeAlarmMetricsResponse data
        :rtype: ApmDescribeAlarmMetricsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_ALARM)
        headers = None
        params = {}
        params['action'] = 'DescribeAlarmMetrics'
        if request.locale is not None:
            params['locale'] = request.locale
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ApmDescribeAlarmMetricsResponse,
        )

    def apm_describe_alarm_policies(self, request, config=None):
        """
        apm_describe_alarm_policies

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ApmDescribeAlarmPoliciesResponse data
        :rtype: ApmDescribeAlarmPoliciesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeAlarmPolicies'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ApmDescribeAlarmPoliciesResponse,
        )

    def apm_describe_alarm_policy(self, request, config=None):
        """
        apm_describe_alarm_policy

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ApmDescribeAlarmPolicyResponse data
        :rtype: ApmDescribeAlarmPolicyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeAlarmPolicy'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ApmDescribeAlarmPolicyResponse,
        )

    def apm_describe_alarms(self, request, config=None):
        """
        apm_describe_alarms

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ApmDescribeAlarmsResponse data
        :rtype: ApmDescribeAlarmsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_ALARM)
        headers = None
        params = {}
        params['action'] = 'DescribeAlarms'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ApmDescribeAlarmsResponse,
        )

    def apm_export_alarm_policies(self, request, config=None):
        """
        apm_export_alarm_policies

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ApmExportAlarmPoliciesResponse data
        :rtype: ApmExportAlarmPoliciesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'ExportAlarmPolicies'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            body_parser=handler.parse_stream,
            model=ApmExportAlarmPoliciesResponse,
        )

    def apm_update_alarm_policy(self, request, config=None):
        """
        apm_update_alarm_policy

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ApmUpdateAlarmPolicyResponse data
        :rtype: ApmUpdateAlarmPolicyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateAlarmPolicy'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ApmUpdateAlarmPolicyResponse,
        )

    def apm_update_alarm_policy_action(self, request, config=None):
        """
        apm_update_alarm_policy_action

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ApmUpdateAlarmPolicyActionResponse data
        :rtype: ApmUpdateAlarmPolicyActionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateAlarmPolicyAction'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ApmUpdateAlarmPolicyActionResponse,
        )

    def apm_update_alarm_policy_state(self, request, config=None):
        """
        apm_update_alarm_policy_state

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ApmUpdateAlarmPolicyStateResponse data
        :rtype: ApmUpdateAlarmPolicyStateResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateAlarmPolicyState'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ApmUpdateAlarmPolicyStateResponse,
        )

    def bind_service_tag(self, request, config=None):
        """
        bind_service_tag

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing BindServiceTagResponse data
        :rtype: BindServiceTagResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'BindServiceTag'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=BindServiceTagResponse,
        )

    def compare_experiment_results(self, request, config=None):
        """
        compare_experiment_results

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CompareExperimentResultsResponse data
        :rtype: CompareExperimentResultsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'CompareExperimentResults'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CompareExperimentResultsResponse,
        )

    def copy_dataset_records(self, request, config=None):
        """
        copy_dataset_records

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CopyDatasetRecordsResponse data
        :rtype: CopyDatasetRecordsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CopyDatasetRecords'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CopyDatasetRecordsResponse,
        )

    def create_agent_api(self, request, config=None):
        """
        create_agent_api

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateAgentApiResponse data
        :rtype: CreateAgentApiResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CreateAgentApi'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateAgentApiResponse,
        )

    def create_annotation_queue(self, request, config=None):
        """
        create_annotation_queue

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateAnnotationQueueResponse data
        :rtype: CreateAnnotationQueueResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CreateAnnotationQueue'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateAnnotationQueueResponse,
        )

    def create_dataset(self, request, config=None):
        """
        create_dataset

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateDatasetResponse data
        :rtype: CreateDatasetResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CreateDataset'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateDatasetResponse,
        )

    def create_dataset_records(self, request, config=None):
        """
        create_dataset_records

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateDatasetRecordsResponse data
        :rtype: CreateDatasetRecordsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CreateDatasetRecords'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateDatasetRecordsResponse,
        )

    def create_evaluation_llm_api(self, request, config=None):
        """
        create_evaluation_llm_api

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateEvaluationLLMApiResponse data
        :rtype: CreateEvaluationLLMApiResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CreateEvaluationLLMApi'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateEvaluationLLMApiResponse,
        )

    def create_evaluation_run(self, request, config=None):
        """
        create_evaluation_run

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateEvaluationRunResponse data
        :rtype: CreateEvaluationRunResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CreateEvaluationRun'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateEvaluationRunResponse,
        )

    def create_evaluation_strategy(self, request, config=None):
        """
        create_evaluation_strategy

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateEvaluationStrategyResponse data
        :rtype: CreateEvaluationStrategyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CreateEvaluationStrategy'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateEvaluationStrategyResponse,
        )

    def create_evaluator(self, request, config=None):
        """
        create_evaluator

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateEvaluatorResponse data
        :rtype: CreateEvaluatorResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CreateEvaluator'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateEvaluatorResponse,
        )

    def create_experiment_run(self, request, config=None):
        """
        create_experiment_run

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateExperimentRunResponse data
        :rtype: CreateExperimentRunResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CreateExperimentRun'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateExperimentRunResponse,
        )

    def create_experiment_strategy(self, request, config=None):
        """
        create_experiment_strategy

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateExperimentStrategyResponse data
        :rtype: CreateExperimentStrategyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CreateExperimentStrategy'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateExperimentStrategyResponse,
        )

    def create_score_config(self, request, config=None):
        """
        create_score_config

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateScoreConfigResponse data
        :rtype: CreateScoreConfigResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'CreateScoreConfig'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateScoreConfigResponse,
        )

    def create_skill(self, request, config=None):
        """
        create_skill

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateSkillResponse data
        :rtype: CreateSkillResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        params = {'action': 'CreateSkill'}
        body, headers = skill_upload(request, 'name')
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=body,
            headers=headers,
            params=params,
            config=merged_config,
            model=CreateSkillResponse,
        )

    def delete_agent_api(self, request, config=None):
        """
        delete_agent_api

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteAgentApiResponse data
        :rtype: DeleteAgentApiResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteAgentApi'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteAgentApiResponse,
        )

    def delete_annotation_queue(self, request, config=None):
        """
        delete_annotation_queue

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteAnnotationQueueResponse data
        :rtype: DeleteAnnotationQueueResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteAnnotationQueue'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteAnnotationQueueResponse,
        )

    def delete_annotation_queue_items(self, request, config=None):
        """
        delete_annotation_queue_items

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteAnnotationQueueItemsResponse data
        :rtype: DeleteAnnotationQueueItemsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteAnnotationQueueItems'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteAnnotationQueueItemsResponse,
        )

    def delete_dataset(self, request, config=None):
        """
        delete_dataset

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteDatasetResponse data
        :rtype: DeleteDatasetResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteDataset'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteDatasetResponse,
        )

    def delete_dataset_records(self, request, config=None):
        """
        delete_dataset_records

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteDatasetRecordsResponse data
        :rtype: DeleteDatasetRecordsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteDatasetRecords'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteDatasetRecordsResponse,
        )

    def delete_evaluation_llm_api(self, request, config=None):
        """
        delete_evaluation_llm_api

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteEvaluationLLMApiResponse data
        :rtype: DeleteEvaluationLLMApiResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteEvaluationLLMApi'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteEvaluationLLMApiResponse,
        )

    def delete_evaluation_strategy(self, request, config=None):
        """
        delete_evaluation_strategy

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteEvaluationStrategyResponse data
        :rtype: DeleteEvaluationStrategyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteEvaluationStrategy'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteEvaluationStrategyResponse,
        )

    def delete_evaluator(self, request, config=None):
        """
        delete_evaluator

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteEvaluatorResponse data
        :rtype: DeleteEvaluatorResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteEvaluator'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteEvaluatorResponse,
        )

    def delete_experiment_runs(self, request, config=None):
        """
        delete_experiment_runs

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteExperimentRunsResponse data
        :rtype: DeleteExperimentRunsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteExperimentRuns'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteExperimentRunsResponse,
        )

    def delete_experiment_strategy(self, request, config=None):
        """
        delete_experiment_strategy

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteExperimentStrategyResponse data
        :rtype: DeleteExperimentStrategyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteExperimentStrategy'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteExperimentStrategyResponse,
        )

    def delete_pipelines(self, request, config=None):
        """
        delete_pipelines

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeletePipelinesResponse data
        :rtype: DeletePipelinesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeletePipelines'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeletePipelinesResponse,
        )

    def delete_services(self, request, config=None):
        """
        delete_services

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteServicesResponse data
        :rtype: DeleteServicesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteServices'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteServicesResponse,
        )

    def delete_skill(self, request, config=None):
        """
        delete_skill

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteSkillResponse data
        :rtype: DeleteSkillResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DeleteSkill'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteSkillResponse,
        )

    def describe_agent_api(self, request, config=None):
        """
        describe_agent_api

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeAgentApiResponse data
        :rtype: DescribeAgentApiResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeAgentApi'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeAgentApiResponse,
        )

    def describe_agent_apis(self, request, config=None):
        """
        describe_agent_apis

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeAgentApisResponse data
        :rtype: DescribeAgentApisResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeAgentApis'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeAgentApisResponse,
        )

    def describe_agent_metric_data(self, request, config=None):
        """
        describe_agent_metric_data

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeAgentMetricDataResponse data
        :rtype: DescribeAgentMetricDataResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeAgentMetricData'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeAgentMetricDataResponse,
        )

    def describe_annotation(self, request, config=None):
        """
        describe_annotation

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeAnnotationResponse data
        :rtype: DescribeAnnotationResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeAnnotation'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeAnnotationResponse,
        )

    def describe_annotation_queue(self, request, config=None):
        """
        describe_annotation_queue

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeAnnotationQueueResponse data
        :rtype: DescribeAnnotationQueueResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeAnnotationQueue'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeAnnotationQueueResponse,
        )

    def describe_annotation_queue_annotators(self, request, config=None):
        """
        describe_annotation_queue_annotators

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeAnnotationQueueAnnotatorsResponse data
        :rtype: DescribeAnnotationQueueAnnotatorsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeAnnotationQueueAnnotators'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeAnnotationQueueAnnotatorsResponse,
        )

    def describe_annotation_queue_items(self, request, config=None):
        """
        describe_annotation_queue_items

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeAnnotationQueueItemsResponse data
        :rtype: DescribeAnnotationQueueItemsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeAnnotationQueueItems'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeAnnotationQueueItemsResponse,
        )

    def describe_annotation_queues(self, request, config=None):
        """
        describe_annotation_queues

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeAnnotationQueuesResponse data
        :rtype: DescribeAnnotationQueuesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeAnnotationQueues'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeAnnotationQueuesResponse,
        )

    def describe_dataset(self, request, config=None):
        """
        describe_dataset

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeDatasetResponse data
        :rtype: DescribeDatasetResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeDataset'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeDatasetResponse,
        )

    def describe_dataset_records(self, request, config=None):
        """
        describe_dataset_records

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeDatasetRecordsResponse data
        :rtype: DescribeDatasetRecordsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeDatasetRecords'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeDatasetRecordsResponse,
        )

    def describe_datasets(self, request, config=None):
        """
        describe_datasets

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeDatasetsResponse data
        :rtype: DescribeDatasetsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeDatasets'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeDatasetsResponse,
        )

    def describe_datasource_schemas(self, config=None):
        """
        describe_datasource_schemas
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeDatasourceSchemasResponse data
        :rtype: DescribeDatasourceSchemasResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeDatasourceSchemas'
        return self._send_request(
            http_methods.POST, path=path, params=params, config=config, model=DescribeDatasourceSchemasResponse
        )

    def describe_db_statement(self, request, config=None):
        """
        describe_db_statement

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeDbStatementResponse data
        :rtype: DescribeDbStatementResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeDbStatement'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeDbStatementResponse,
        )

    def describe_default_config(self, config=None):
        """
        describe_default_config
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeDefaultConfigResponse data
        :rtype: DescribeDefaultConfigResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeDefaultConfig'
        return self._send_request(
            http_methods.POST, path=path, params=params, config=config, model=DescribeDefaultConfigResponse
        )

    def describe_dimension_values(self, request, config=None):
        """
        describe_dimension_values

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeDimensionValuesResponse data
        :rtype: DescribeDimensionValuesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeDimensionValues'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeDimensionValuesResponse,
        )

    def describe_env(self, config=None):
        """
        describe_env
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEnvResponse data
        :rtype: DescribeEnvResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeEnv'
        return self._send_request(
            http_methods.POST, path=path, params=params, config=config, model=DescribeEnvResponse
        )

    def describe_evaluation_llm_api(self, request, config=None):
        """
        describe_evaluation_llm_api

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluationLLMApiResponse data
        :rtype: DescribeEvaluationLLMApiResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluationLLMApi'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluationLLMApiResponse,
        )

    def describe_evaluation_llm_apis(self, request, config=None):
        """
        describe_evaluation_llm_apis

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluationLLMApisResponse data
        :rtype: DescribeEvaluationLLMApisResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluationLLMApis'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluationLLMApisResponse,
        )

    def describe_evaluation_result(self, request, config=None):
        """
        describe_evaluation_result

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluationResultResponse data
        :rtype: DescribeEvaluationResultResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluationResult'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluationResultResponse,
        )

    def describe_evaluation_result_groups(self, request, config=None):
        """
        describe_evaluation_result_groups

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluationResultGroupsResponse data
        :rtype: DescribeEvaluationResultGroupsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluationResultGroups'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluationResultGroupsResponse,
        )

    def describe_evaluation_results(self, request, config=None):
        """
        describe_evaluation_results

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluationResultsResponse data
        :rtype: DescribeEvaluationResultsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluationResults'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluationResultsResponse,
        )

    def describe_evaluation_run(self, request, config=None):
        """
        describe_evaluation_run

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluationRunResponse data
        :rtype: DescribeEvaluationRunResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluationRun'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluationRunResponse,
        )

    def describe_evaluation_run_overview(self, request, config=None):
        """
        describe_evaluation_run_overview

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluationRunOverviewResponse data
        :rtype: DescribeEvaluationRunOverviewResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluationRunOverview'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluationRunOverviewResponse,
        )

    def describe_evaluation_runs(self, request, config=None):
        """
        describe_evaluation_runs

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluationRunsResponse data
        :rtype: DescribeEvaluationRunsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluationRuns'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluationRunsResponse,
        )

    def describe_evaluation_strategies(self, request, config=None):
        """
        describe_evaluation_strategies

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluationStrategiesResponse data
        :rtype: DescribeEvaluationStrategiesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluationStrategies'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluationStrategiesResponse,
        )

    def describe_evaluation_strategy(self, request, config=None):
        """
        describe_evaluation_strategy

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluationStrategyResponse data
        :rtype: DescribeEvaluationStrategyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluationStrategy'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluationStrategyResponse,
        )

    def describe_evaluator(self, request, config=None):
        """
        describe_evaluator

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluatorResponse data
        :rtype: DescribeEvaluatorResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluator'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluatorResponse,
        )

    def describe_evaluator_tags(self, request, config=None):
        """
        describe_evaluator_tags

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluatorTagsResponse data
        :rtype: DescribeEvaluatorTagsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluatorTags'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluatorTagsResponse,
        )

    def describe_evaluators(self, request, config=None):
        """
        describe_evaluators

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeEvaluatorsResponse data
        :rtype: DescribeEvaluatorsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeEvaluators'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeEvaluatorsResponse,
        )

    def describe_exceptions(self, request, config=None):
        """
        describe_exceptions

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeExceptionsResponse data
        :rtype: DescribeExceptionsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeExceptions'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeExceptionsResponse,
        )

    def describe_experiment_results(self, request, config=None):
        """
        describe_experiment_results

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeExperimentResultsResponse data
        :rtype: DescribeExperimentResultsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeExperimentResults'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeExperimentResultsResponse,
        )

    def describe_experiment_results_statistics(self, request, config=None):
        """
        describe_experiment_results_statistics

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeExperimentResultsStatisticsResponse data
        :rtype: DescribeExperimentResultsStatisticsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeExperimentResultsStatistics'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeExperimentResultsStatisticsResponse,
        )

    def describe_experiment_run(self, request, config=None):
        """
        describe_experiment_run

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeExperimentRunResponse data
        :rtype: DescribeExperimentRunResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeExperimentRun'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeExperimentRunResponse,
        )

    def describe_experiment_runs(self, request, config=None):
        """
        describe_experiment_runs

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeExperimentRunsResponse data
        :rtype: DescribeExperimentRunsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeExperimentRuns'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeExperimentRunsResponse,
        )

    def describe_experiment_strategies(self, request, config=None):
        """
        describe_experiment_strategies

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeExperimentStrategiesResponse data
        :rtype: DescribeExperimentStrategiesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeExperimentStrategies'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeExperimentStrategiesResponse,
        )

    def describe_experiment_strategy(self, request, config=None):
        """
        describe_experiment_strategy

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeExperimentStrategyResponse data
        :rtype: DescribeExperimentStrategyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeExperimentStrategy'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeExperimentStrategyResponse,
        )

    def describe_experiment_strategy_statistics(self, request, config=None):
        """
        describe_experiment_strategy_statistics

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeExperimentStrategyStatisticsResponse data
        :rtype: DescribeExperimentStrategyStatisticsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeExperimentStrategyStatistics'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeExperimentStrategyStatisticsResponse,
        )

    def describe_llm_dimension_values(self, request, config=None):
        """
        describe_llm_dimension_values

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeLLMDimensionValuesResponse data
        :rtype: DescribeLLMDimensionValuesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeLLMDimensionValues'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeLLMDimensionValuesResponse,
        )

    def describe_llm_metric_data(self, request, config=None):
        """
        describe_llm_metric_data

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeLLMMetricDataResponse data
        :rtype: DescribeLLMMetricDataResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeLLMMetricData'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeLLMMetricDataResponse,
        )

    def describe_llm_services(self, request, config=None):
        """
        describe_llm_services

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeLLMServicesResponse data
        :rtype: DescribeLLMServicesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeLLMServices'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeLLMServicesResponse,
        )

    def describe_llm_session(self, request, config=None):
        """
        describe_llm_session

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeLLMSessionResponse data
        :rtype: DescribeLLMSessionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeLLMSession'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeLLMSessionResponse,
        )

    def describe_llm_session_traces(self, request, config=None):
        """
        describe_llm_session_traces

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeLLMSessionTracesResponse data
        :rtype: DescribeLLMSessionTracesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeLLMSessionTraces'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeLLMSessionTracesResponse,
        )

    def describe_llm_sessions(self, request, config=None):
        """
        describe_llm_sessions

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeLLMSessionsResponse data
        :rtype: DescribeLLMSessionsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeLLMSessions'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeLLMSessionsResponse,
        )

    def describe_llm_sessions_statistics(self, request, config=None):
        """
        describe_llm_sessions_statistics

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeLLMSessionsStatisticsResponse data
        :rtype: DescribeLLMSessionsStatisticsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeLLMSessionsStatistics'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeLLMSessionsStatisticsResponse,
        )

    def describe_llm_spans(self, request, config=None):
        """
        describe_llm_spans

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeLLMSpansResponse data
        :rtype: DescribeLLMSpansResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeLLMSpans'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeLLMSpansResponse,
        )

    def describe_llm_trace(self, request, config=None):
        """
        describe_llm_trace

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeLLMTraceResponse data
        :rtype: DescribeLLMTraceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeLLMTrace'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeLLMTraceResponse,
        )

    def describe_llm_traces(self, request, config=None):
        """
        describe_llm_traces

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeLLMTracesResponse data
        :rtype: DescribeLLMTracesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeLLMTraces'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeLLMTracesResponse,
        )

    def describe_llm_traces_statistics(self, request, config=None):
        """
        describe_llm_traces_statistics

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeLLMTracesStatisticsResponse data
        :rtype: DescribeLLMTracesStatisticsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeLLMTracesStatistics'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeLLMTracesStatisticsResponse,
        )

    def describe_llm_users(self, request, config=None):
        """
        describe_llm_users

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeLLMUsersResponse data
        :rtype: DescribeLLMUsersResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeLLMUsers'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeLLMUsersResponse,
        )

    def describe_metric_data(self, request, config=None):
        """
        describe_metric_data

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeMetricDataResponse data
        :rtype: DescribeMetricDataResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeMetricData'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeMetricDataResponse,
        )

    def describe_pipeline(self, request, config=None):
        """
        describe_pipeline

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribePipelineResponse data
        :rtype: DescribePipelineResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribePipeline'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribePipelineResponse,
        )

    def describe_pipeline_stat(self, request, config=None):
        """
        describe_pipeline_stat

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribePipelineStatResponse data
        :rtype: DescribePipelineStatResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribePipelineStat'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribePipelineStatResponse,
        )

    def describe_pipelines(self, request, config=None):
        """
        describe_pipelines

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribePipelinesResponse data
        :rtype: DescribePipelinesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribePipelines'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribePipelinesResponse,
        )

    def describe_retention_limit(self, config=None):
        """
        describe_retention_limit
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeRetentionLimitResponse data
        :rtype: DescribeRetentionLimitResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeRetentionLimit'
        return self._send_request(
            http_methods.POST, path=path, params=params, config=config, model=DescribeRetentionLimitResponse
        )

    def describe_score_config(self, request, config=None):
        """
        describe_score_config

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeScoreConfigResponse data
        :rtype: DescribeScoreConfigResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeScoreConfig'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeScoreConfigResponse,
        )

    def describe_score_configs(self, request, config=None):
        """
        describe_score_configs

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeScoreConfigsResponse data
        :rtype: DescribeScoreConfigsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeScoreConfigs'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeScoreConfigsResponse,
        )

    def describe_service_config(self, request, config=None):
        """
        describe_service_config

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeServiceConfigResponse data
        :rtype: DescribeServiceConfigResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeServiceConfig'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeServiceConfigResponse,
        )

    def describe_services_metrics(self, request, config=None):
        """
        describe_services_metrics

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeServicesMetricsResponse data
        :rtype: DescribeServicesMetricsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeServicesMetrics'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeServicesMetricsResponse,
        )

    def describe_services_names(self, request, config=None):
        """
        describe_services_names

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeServicesNamesResponse data
        :rtype: DescribeServicesNamesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeServicesNames'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeServicesNamesResponse,
        )

    def describe_skill(self, request, config=None):
        """
        describe_skill

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeSkillResponse data
        :rtype: DescribeSkillResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeSkill'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeSkillResponse,
        )

    def describe_skills(self, request, config=None):
        """
        describe_skills

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeSkillsResponse data
        :rtype: DescribeSkillsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'DescribeSkills'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeSkillsResponse,
        )

    def describe_span_field_values(self, request, config=None):
        """
        describe_span_field_values

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeSpanFieldValuesResponse data
        :rtype: DescribeSpanFieldValuesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeSpanFieldValues'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeSpanFieldValuesResponse,
        )

    def describe_spans(self, request, config=None):
        """
        describe_spans

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeSpansResponse data
        :rtype: DescribeSpansResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeSpans'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeSpansResponse,
        )

    def describe_topology(self, request, config=None):
        """
        describe_topology

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeTopologyResponse data
        :rtype: DescribeTopologyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeTopology'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeTopologyResponse,
        )

    def describe_trace(self, request, config=None):
        """
        describe_trace

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeTraceResponse data
        :rtype: DescribeTraceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeTrace'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeTraceResponse,
        )

    def describe_trace_metric_data(self, request, config=None):
        """
        describe_trace_metric_data

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeTraceMetricDataResponse data
        :rtype: DescribeTraceMetricDataResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeTraceMetricData'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeTraceMetricDataResponse,
        )

    def describe_trajectories(self, request, config=None):
        """
        describe_trajectories

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeTrajectoriesResponse data
        :rtype: DescribeTrajectoriesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeTrajectories'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeTrajectoriesResponse,
        )

    def describe_trajectory(self, request, config=None):
        """
        describe_trajectory

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeTrajectoryResponse data
        :rtype: DescribeTrajectoryResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeTrajectory'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeTrajectoryResponse,
        )

    def describe_trajectory_pipeline(self, config=None):
        """
        describe_trajectory_pipeline
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeTrajectoryPipelineResponse data
        :rtype: DescribeTrajectoryPipelineResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'DescribeTrajectoryPipeline'
        return self._send_request(
            http_methods.POST, path=path, params=params, config=config, model=DescribeTrajectoryPipelineResponse
        )

    def export_annotation_queue_items(self, request, config=None):
        """
        export_annotation_queue_items

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ExportAnnotationQueueItemsResponse data
        :rtype: ExportAnnotationQueueItemsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'ExportAnnotationQueueItems'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            body_parser=handler.parse_stream,
            model=ExportAnnotationQueueItemsResponse,
        )

    def export_compare_experiment_results(self, request, config=None):
        """
        export_compare_experiment_results

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ExportCompareExperimentResultsResponse data
        :rtype: ExportCompareExperimentResultsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'ExportCompareExperimentResults'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            body_parser=handler.parse_stream,
            model=ExportCompareExperimentResultsResponse,
        )

    def export_dataset_records(self, request, config=None):
        """
        export_dataset_records

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ExportDatasetRecordsResponse data
        :rtype: ExportDatasetRecordsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'ExportDatasetRecords'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            body_parser=handler.parse_stream,
            model=ExportDatasetRecordsResponse,
        )

    def export_experiment_results(self, request, config=None):
        """
        export_experiment_results

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ExportExperimentResultsResponse data
        :rtype: ExportExperimentResultsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'ExportExperimentResults'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            body_parser=handler.parse_stream,
            model=ExportExperimentResultsResponse,
        )

    def export_trajectories(self, request, config=None):
        """
        export_trajectories

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ExportTrajectoriesResponse data
        :rtype: ExportTrajectoriesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM, ApmClient.CONSTANT_QUERY)
        headers = None
        params = {}
        params['action'] = 'ExportTrajectories'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            body_parser=handler.parse_stream,
            model=ExportTrajectoriesResponse,
        )

    def preview_dataset_records(self, request, config=None):
        """
        preview_dataset_records

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing PreviewDatasetRecordsResponse data
        :rtype: PreviewDatasetRecordsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'PreviewDatasetRecords'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=PreviewDatasetRecordsResponse,
        )

    def save_annotation(self, request, config=None):
        """
        save_annotation

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing SaveAnnotationResponse data
        :rtype: SaveAnnotationResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'SaveAnnotation'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=SaveAnnotationResponse,
        )

    def update_agent_api(self, request, config=None):
        """
        update_agent_api

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateAgentApiResponse data
        :rtype: UpdateAgentApiResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateAgentApi'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateAgentApiResponse,
        )

    def update_annotation_queue(self, request, config=None):
        """
        update_annotation_queue

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateAnnotationQueueResponse data
        :rtype: UpdateAnnotationQueueResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateAnnotationQueue'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateAnnotationQueueResponse,
        )

    def update_dataset(self, request, config=None):
        """
        update_dataset

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateDatasetResponse data
        :rtype: UpdateDatasetResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateDataset'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateDatasetResponse,
        )

    def update_dataset_records(self, request, config=None):
        """
        update_dataset_records

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateDatasetRecordsResponse data
        :rtype: UpdateDatasetRecordsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateDatasetRecords'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateDatasetRecordsResponse,
        )

    def update_evaluation_llm_api(self, request, config=None):
        """
        update_evaluation_llm_api

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateEvaluationLLMApiResponse data
        :rtype: UpdateEvaluationLLMApiResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateEvaluationLLMApi'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateEvaluationLLMApiResponse,
        )

    def update_evaluation_run_status(self, request, config=None):
        """
        update_evaluation_run_status

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateEvaluationRunStatusResponse data
        :rtype: UpdateEvaluationRunStatusResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateEvaluationRunStatus'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateEvaluationRunStatusResponse,
        )

    def update_evaluation_strategy(self, request, config=None):
        """
        update_evaluation_strategy

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateEvaluationStrategyResponse data
        :rtype: UpdateEvaluationStrategyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateEvaluationStrategy'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateEvaluationStrategyResponse,
        )

    def update_evaluator(self, request, config=None):
        """
        update_evaluator

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateEvaluatorResponse data
        :rtype: UpdateEvaluatorResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateEvaluator'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateEvaluatorResponse,
        )

    def update_experiment_run(self, request, config=None):
        """
        update_experiment_run

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateExperimentRunResponse data
        :rtype: UpdateExperimentRunResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateExperimentRun'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateExperimentRunResponse,
        )

    def update_experiment_run_statistics_delta(self, request, config=None):
        """
        update_experiment_run_statistics_delta

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateExperimentRunStatisticsDeltaResponse data
        :rtype: UpdateExperimentRunStatisticsDeltaResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateExperimentRunStatisticsDelta'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateExperimentRunStatisticsDeltaResponse,
        )

    def update_experiment_strategy(self, request, config=None):
        """
        update_experiment_strategy

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateExperimentStrategyResponse data
        :rtype: UpdateExperimentStrategyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateExperimentStrategy'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateExperimentStrategyResponse,
        )

    def update_pipeline_state(self, request, config=None):
        """
        update_pipeline_state

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdatePipelineStateResponse data
        :rtype: UpdatePipelineStateResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdatePipelineState'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdatePipelineStateResponse,
        )

    def update_score_config(self, request, config=None):
        """
        update_score_config

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateScoreConfigResponse data
        :rtype: UpdateScoreConfigResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateScoreConfig'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateScoreConfigResponse,
        )

    def update_service_config(self, request, config=None):
        """
        update_service_config

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateServiceConfigResponse data
        :rtype: UpdateServiceConfigResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateServiceConfig'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateServiceConfigResponse,
        )

    def update_skill(self, request, config=None):
        """
        update_skill

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateSkillResponse data
        :rtype: UpdateSkillResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        params = {'action': 'UpdateSkill'}
        body, headers = skill_upload(request, 'id')
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=body,
            headers=headers,
            params=params,
            config=merged_config,
            model=UpdateSkillResponse,
        )

    def update_trajectory_pipeline_state(self, request, config=None):
        """
        update_trajectory_pipeline_state

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateTrajectoryPipelineStateResponse data
        :rtype: UpdateTrajectoryPipelineStateResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'UpdateTrajectoryPipelineState'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateTrajectoryPipelineStateResponse,
        )

    def validate_evaluation_llm_api(self, request, config=None):
        """
        validate_evaluation_llm_api

        :param request: Request entity containing all parameters
        :type request: ApmClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ValidateEvaluationLLMApiResponse data
        :rtype: ValidateEvaluationLLMApiResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', ApmClient.CONSTANT_V1, ApmClient.CONSTANT_APM)
        headers = None
        params = {}
        params['action'] = 'ValidateEvaluationLLMApi'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ValidateEvaluationLLMApiResponse,
        )

    def _merge_config(self, config=None):
        """
        :param config:
        :type config: baiducloud_python_sdk_core.BceClientConfiguration
        """
        if config is None:
            return self.config
        else:
            new_config = copy.copy(self.config)
            new_config.merge_non_none_values(config)
            return new_config

    def _send_request(
        self, http_method, path, body=None, headers=None, params=None, config=None, body_parser=None, model=None
    ):
        """
        Send an HTTP request to the service endpoint.

        :param http_method: HTTP method (GET, POST, PUT, DELETE, etc.)
        :type http_method: bytes
        :param path: Request path
        :type path: bytes
        :param body: Optional request body
        :type body: str or bytes
        :param headers: Optional HTTP headers
        :type headers: dict
        :param params: Optional query parameters
        :type params: dict
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration
        :param body_parser: Optional custom body parser function
        :type body_parser: callable
        :param model: Optional response model class for deserialization
        :type model: class

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network connection failure, SSL errors, etc.)
        :raises BceServerError: Server returned error response
        """
        config = self._merge_config(config)
        if body_parser is None:
            body_parser = handler.parse_json
        if headers is None:
            headers = {b'Accept': b'*/*', b'Content-Type': b'application/json;charset=utf-8'}
        sign_fn, params = self._choose_signer(config, params)
        return bce_http_client.send_request(
            config, sign_fn, [handler.parse_error, body_parser], http_method, path, body, headers, params, model=model
        )
