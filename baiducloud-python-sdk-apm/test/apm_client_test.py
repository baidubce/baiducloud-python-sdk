import unittest

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_apm.api.apm_client import ApmClient
from baiducloud_python_sdk_apm import models as apm_models


class ApmClientTest(unittest.TestCase):
    """ApmClient unit test stubs"""

    def setUp(self):
        """
        set up
        """
        HOST = b''
        AK = b''
        SK = b''

        # ==== AK/SK 鉴权 ====
        config = BceClientConfiguration(credentials=BceCredentials(AK, SK), endpoint=HOST)

        self.client = ApmClient(config)

    def tearDown(self):
        """
        tear down
        """
        self.the_client = None

    def test_add_annotation_queue_items(self):
        self.client.add_annotation_queue_items(apm_models.AddAnnotationQueueItemsRequest())

    def test_apm_create_alarm_policy(self):
        self.client.apm_create_alarm_policy(apm_models.ApmCreateAlarmPolicyRequest())

    def test_apm_delete_alarm_policy(self):
        self.client.apm_delete_alarm_policy(apm_models.ApmDeleteAlarmPolicyRequest())

    def test_apm_describe_alarm(self):
        self.client.apm_describe_alarm(apm_models.ApmDescribeAlarmRequest())

    def test_apm_describe_alarm_metrics(self):
        self.client.apm_describe_alarm_metrics(apm_models.ApmDescribeAlarmMetricsRequest())

    def test_apm_describe_alarm_policies(self):
        self.client.apm_describe_alarm_policies(apm_models.ApmDescribeAlarmPoliciesRequest())

    def test_apm_describe_alarm_policy(self):
        self.client.apm_describe_alarm_policy(apm_models.ApmDescribeAlarmPolicyRequest())

    def test_apm_describe_alarms(self):
        self.client.apm_describe_alarms(apm_models.ApmDescribeAlarmsRequest())

    def test_apm_export_alarm_policies(self):
        self.client.apm_export_alarm_policies(apm_models.ApmExportAlarmPoliciesRequest())

    def test_apm_update_alarm_policy(self):
        self.client.apm_update_alarm_policy(apm_models.ApmUpdateAlarmPolicyRequest())

    def test_apm_update_alarm_policy_action(self):
        self.client.apm_update_alarm_policy_action(apm_models.ApmUpdateAlarmPolicyActionRequest())

    def test_apm_update_alarm_policy_state(self):
        self.client.apm_update_alarm_policy_state(apm_models.ApmUpdateAlarmPolicyStateRequest())

    def test_bind_service_tag(self):
        self.client.bind_service_tag(apm_models.BindServiceTagRequest())

    def test_compare_experiment_results(self):
        self.client.compare_experiment_results(apm_models.CompareExperimentResultsRequest())

    def test_copy_dataset_records(self):
        self.client.copy_dataset_records(apm_models.CopyDatasetRecordsRequest())

    def test_create_agent_api(self):
        self.client.create_agent_api(apm_models.CreateAgentApiRequest())

    def test_create_annotation_queue(self):
        self.client.create_annotation_queue(apm_models.CreateAnnotationQueueRequest())

    def test_create_dataset(self):
        self.client.create_dataset(apm_models.CreateDatasetRequest())

    def test_create_dataset_records(self):
        self.client.create_dataset_records(apm_models.CreateDatasetRecordsRequest())

    def test_create_evaluation_llm_api(self):
        self.client.create_evaluation_llm_api(apm_models.CreateEvaluationLLMApiRequest())

    def test_create_evaluation_run(self):
        self.client.create_evaluation_run(apm_models.CreateEvaluationRunRequest())

    def test_create_evaluation_strategy(self):
        self.client.create_evaluation_strategy(apm_models.CreateEvaluationStrategyRequest())

    def test_create_evaluator(self):
        self.client.create_evaluator(apm_models.CreateEvaluatorRequest())

    def test_create_experiment_run(self):
        self.client.create_experiment_run(apm_models.CreateExperimentRunRequest())

    def test_create_experiment_strategy(self):
        self.client.create_experiment_strategy(apm_models.CreateExperimentStrategyRequest())

    def test_create_score_config(self):
        self.client.create_score_config(apm_models.CreateScoreConfigRequest())

    def test_create_skill(self):
        self.client.create_skill(apm_models.CreateSkillRequest())

    def test_delete_agent_api(self):
        self.client.delete_agent_api(apm_models.DeleteAgentApiRequest())

    def test_delete_annotation_queue(self):
        self.client.delete_annotation_queue(apm_models.DeleteAnnotationQueueRequest())

    def test_delete_annotation_queue_items(self):
        self.client.delete_annotation_queue_items(apm_models.DeleteAnnotationQueueItemsRequest())

    def test_delete_dataset(self):
        self.client.delete_dataset(apm_models.DeleteDatasetRequest())

    def test_delete_dataset_records(self):
        self.client.delete_dataset_records(apm_models.DeleteDatasetRecordsRequest())

    def test_delete_evaluation_llm_api(self):
        self.client.delete_evaluation_llm_api(apm_models.DeleteEvaluationLLMApiRequest())

    def test_delete_evaluation_strategy(self):
        self.client.delete_evaluation_strategy(apm_models.DeleteEvaluationStrategyRequest())

    def test_delete_evaluator(self):
        self.client.delete_evaluator(apm_models.DeleteEvaluatorRequest())

    def test_delete_experiment_runs(self):
        self.client.delete_experiment_runs(apm_models.DeleteExperimentRunsRequest())

    def test_delete_experiment_strategy(self):
        self.client.delete_experiment_strategy(apm_models.DeleteExperimentStrategyRequest())

    def test_delete_pipelines(self):
        self.client.delete_pipelines(apm_models.DeletePipelinesRequest())

    def test_delete_services(self):
        self.client.delete_services(apm_models.DeleteServicesRequest())

    def test_delete_skill(self):
        self.client.delete_skill(apm_models.DeleteSkillRequest())

    def test_describe_agent_api(self):
        self.client.describe_agent_api(apm_models.DescribeAgentApiRequest())

    def test_describe_agent_apis(self):
        self.client.describe_agent_apis(apm_models.DescribeAgentApisRequest())

    def test_describe_agent_metric_data(self):
        self.client.describe_agent_metric_data(apm_models.DescribeAgentMetricDataRequest())

    def test_describe_annotation(self):
        self.client.describe_annotation(apm_models.DescribeAnnotationRequest())

    def test_describe_annotation_queue(self):
        self.client.describe_annotation_queue(apm_models.DescribeAnnotationQueueRequest())

    def test_describe_annotation_queue_annotators(self):
        self.client.describe_annotation_queue_annotators(apm_models.DescribeAnnotationQueueAnnotatorsRequest())

    def test_describe_annotation_queue_items(self):
        self.client.describe_annotation_queue_items(apm_models.DescribeAnnotationQueueItemsRequest())

    def test_describe_annotation_queues(self):
        self.client.describe_annotation_queues(apm_models.DescribeAnnotationQueuesRequest())

    def test_describe_dataset(self):
        self.client.describe_dataset(apm_models.DescribeDatasetRequest())

    def test_describe_dataset_records(self):
        self.client.describe_dataset_records(apm_models.DescribeDatasetRecordsRequest())

    def test_describe_datasets(self):
        self.client.describe_datasets(apm_models.DescribeDatasetsRequest())

    def test_describe_datasource_schemas(self):
        self.client.describe_datasource_schemas()

    def test_describe_db_statement(self):
        self.client.describe_db_statement(apm_models.DescribeDbStatementRequest())

    def test_describe_default_config(self):
        self.client.describe_default_config()

    def test_describe_dimension_values(self):
        self.client.describe_dimension_values(apm_models.DescribeDimensionValuesRequest())

    def test_describe_env(self):
        self.client.describe_env()

    def test_describe_evaluation_llm_api(self):
        self.client.describe_evaluation_llm_api(apm_models.DescribeEvaluationLLMApiRequest())

    def test_describe_evaluation_llm_apis(self):
        self.client.describe_evaluation_llm_apis(apm_models.DescribeEvaluationLLMApisRequest())

    def test_describe_evaluation_result(self):
        self.client.describe_evaluation_result(apm_models.DescribeEvaluationResultRequest())

    def test_describe_evaluation_result_groups(self):
        self.client.describe_evaluation_result_groups(apm_models.DescribeEvaluationResultGroupsRequest())

    def test_describe_evaluation_results(self):
        self.client.describe_evaluation_results(apm_models.DescribeEvaluationResultsRequest())

    def test_describe_evaluation_run(self):
        self.client.describe_evaluation_run(apm_models.DescribeEvaluationRunRequest())

    def test_describe_evaluation_run_overview(self):
        self.client.describe_evaluation_run_overview(apm_models.DescribeEvaluationRunOverviewRequest())

    def test_describe_evaluation_runs(self):
        self.client.describe_evaluation_runs(apm_models.DescribeEvaluationRunsRequest())

    def test_describe_evaluation_strategies(self):
        self.client.describe_evaluation_strategies(apm_models.DescribeEvaluationStrategiesRequest())

    def test_describe_evaluation_strategy(self):
        self.client.describe_evaluation_strategy(apm_models.DescribeEvaluationStrategyRequest())

    def test_describe_evaluator(self):
        self.client.describe_evaluator(apm_models.DescribeEvaluatorRequest())

    def test_describe_evaluator_tags(self):
        self.client.describe_evaluator_tags(apm_models.DescribeEvaluatorTagsRequest())

    def test_describe_evaluators(self):
        self.client.describe_evaluators(apm_models.DescribeEvaluatorsRequest())

    def test_describe_exceptions(self):
        self.client.describe_exceptions(apm_models.DescribeExceptionsRequest())

    def test_describe_experiment_results(self):
        self.client.describe_experiment_results(apm_models.DescribeExperimentResultsRequest())

    def test_describe_experiment_results_statistics(self):
        self.client.describe_experiment_results_statistics(apm_models.DescribeExperimentResultsStatisticsRequest())

    def test_describe_experiment_run(self):
        self.client.describe_experiment_run(apm_models.DescribeExperimentRunRequest())

    def test_describe_experiment_runs(self):
        self.client.describe_experiment_runs(apm_models.DescribeExperimentRunsRequest())

    def test_describe_experiment_strategies(self):
        self.client.describe_experiment_strategies(apm_models.DescribeExperimentStrategiesRequest())

    def test_describe_experiment_strategy(self):
        self.client.describe_experiment_strategy(apm_models.DescribeExperimentStrategyRequest())

    def test_describe_experiment_strategy_statistics(self):
        self.client.describe_experiment_strategy_statistics(apm_models.DescribeExperimentStrategyStatisticsRequest())

    def test_describe_llm_dimension_values(self):
        self.client.describe_llm_dimension_values(apm_models.DescribeLLMDimensionValuesRequest())

    def test_describe_llm_metric_data(self):
        self.client.describe_llm_metric_data(apm_models.DescribeLLMMetricDataRequest())

    def test_describe_llm_services(self):
        self.client.describe_llm_services(apm_models.DescribeLLMServicesRequest())

    def test_describe_llm_session(self):
        self.client.describe_llm_session(apm_models.DescribeLLMSessionRequest())

    def test_describe_llm_session_traces(self):
        self.client.describe_llm_session_traces(apm_models.DescribeLLMSessionTracesRequest())

    def test_describe_llm_sessions(self):
        self.client.describe_llm_sessions(apm_models.DescribeLLMSessionsRequest())

    def test_describe_llm_sessions_statistics(self):
        self.client.describe_llm_sessions_statistics(apm_models.DescribeLLMSessionsStatisticsRequest())

    def test_describe_llm_spans(self):
        self.client.describe_llm_spans(apm_models.DescribeLLMSpansRequest())

    def test_describe_llm_trace(self):
        self.client.describe_llm_trace(apm_models.DescribeLLMTraceRequest())

    def test_describe_llm_traces(self):
        self.client.describe_llm_traces(apm_models.DescribeLLMTracesRequest())

    def test_describe_llm_traces_statistics(self):
        self.client.describe_llm_traces_statistics(apm_models.DescribeLLMTracesStatisticsRequest())

    def test_describe_llm_users(self):
        self.client.describe_llm_users(apm_models.DescribeLLMUsersRequest())

    def test_describe_metric_data(self):
        self.client.describe_metric_data(apm_models.DescribeMetricDataRequest())

    def test_describe_pipeline(self):
        self.client.describe_pipeline(apm_models.DescribePipelineRequest())

    def test_describe_pipeline_stat(self):
        self.client.describe_pipeline_stat(apm_models.DescribePipelineStatRequest())

    def test_describe_pipelines(self):
        self.client.describe_pipelines(apm_models.DescribePipelinesRequest())

    def test_describe_retention_limit(self):
        self.client.describe_retention_limit()

    def test_describe_score_config(self):
        self.client.describe_score_config(apm_models.DescribeScoreConfigRequest())

    def test_describe_score_configs(self):
        self.client.describe_score_configs(apm_models.DescribeScoreConfigsRequest())

    def test_describe_service_config(self):
        self.client.describe_service_config(apm_models.DescribeServiceConfigRequest())

    def test_describe_services_metrics(self):
        self.client.describe_services_metrics(apm_models.DescribeServicesMetricsRequest())

    def test_describe_services_names(self):
        self.client.describe_services_names(apm_models.DescribeServicesNamesRequest())

    def test_describe_skill(self):
        self.client.describe_skill(apm_models.DescribeSkillRequest())

    def test_describe_skills(self):
        self.client.describe_skills(apm_models.DescribeSkillsRequest())

    def test_describe_span_field_values(self):
        self.client.describe_span_field_values(apm_models.DescribeSpanFieldValuesRequest())

    def test_describe_spans(self):
        self.client.describe_spans(apm_models.DescribeSpansRequest())

    def test_describe_topology(self):
        self.client.describe_topology(apm_models.DescribeTopologyRequest())

    def test_describe_trace(self):
        self.client.describe_trace(apm_models.DescribeTraceRequest())

    def test_describe_trace_metric_data(self):
        self.client.describe_trace_metric_data(apm_models.DescribeTraceMetricDataRequest())

    def test_describe_trajectories(self):
        self.client.describe_trajectories(apm_models.DescribeTrajectoriesRequest())

    def test_describe_trajectory(self):
        self.client.describe_trajectory(apm_models.DescribeTrajectoryRequest())

    def test_describe_trajectory_pipeline(self):
        self.client.describe_trajectory_pipeline()

    def test_export_annotation_queue_items(self):
        self.client.export_annotation_queue_items(apm_models.ExportAnnotationQueueItemsRequest())

    def test_export_compare_experiment_results(self):
        self.client.export_compare_experiment_results(apm_models.ExportCompareExperimentResultsRequest())

    def test_export_dataset_records(self):
        self.client.export_dataset_records(apm_models.ExportDatasetRecordsRequest())

    def test_export_experiment_results(self):
        self.client.export_experiment_results(apm_models.ExportExperimentResultsRequest())

    def test_export_trajectories(self):
        self.client.export_trajectories(apm_models.ExportTrajectoriesRequest())

    def test_preview_dataset_records(self):
        self.client.preview_dataset_records(apm_models.PreviewDatasetRecordsRequest())

    def test_save_annotation(self):
        self.client.save_annotation(apm_models.SaveAnnotationRequest())

    def test_update_agent_api(self):
        self.client.update_agent_api(apm_models.UpdateAgentApiRequest())

    def test_update_annotation_queue(self):
        self.client.update_annotation_queue(apm_models.UpdateAnnotationQueueRequest())

    def test_update_dataset(self):
        self.client.update_dataset(apm_models.UpdateDatasetRequest())

    def test_update_dataset_records(self):
        self.client.update_dataset_records(apm_models.UpdateDatasetRecordsRequest())

    def test_update_evaluation_llm_api(self):
        self.client.update_evaluation_llm_api(apm_models.UpdateEvaluationLLMApiRequest())

    def test_update_evaluation_run_status(self):
        self.client.update_evaluation_run_status(apm_models.UpdateEvaluationRunStatusRequest())

    def test_update_evaluation_strategy(self):
        self.client.update_evaluation_strategy(apm_models.UpdateEvaluationStrategyRequest())

    def test_update_evaluator(self):
        self.client.update_evaluator(apm_models.UpdateEvaluatorRequest())

    def test_update_experiment_run(self):
        self.client.update_experiment_run(apm_models.UpdateExperimentRunRequest())

    def test_update_experiment_run_statistics_delta(self):
        self.client.update_experiment_run_statistics_delta(apm_models.UpdateExperimentRunStatisticsDeltaRequest())

    def test_update_experiment_strategy(self):
        self.client.update_experiment_strategy(apm_models.UpdateExperimentStrategyRequest())

    def test_update_pipeline_state(self):
        self.client.update_pipeline_state(apm_models.UpdatePipelineStateRequest())

    def test_update_score_config(self):
        self.client.update_score_config(apm_models.UpdateScoreConfigRequest())

    def test_update_service_config(self):
        self.client.update_service_config(apm_models.UpdateServiceConfigRequest())

    def test_update_skill(self):
        self.client.update_skill(apm_models.UpdateSkillRequest())

    def test_update_trajectory_pipeline_state(self):
        self.client.update_trajectory_pipeline_state(apm_models.UpdateTrajectoryPipelineStateRequest())

    def test_validate_evaluation_llm_api(self):
        self.client.validate_evaluation_llm_api(apm_models.ValidateEvaluationLLMApiRequest())


if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(ApmClientTest("test_add_annotation_queue_items"))
    suite.addTest(ApmClientTest("test_apm_create_alarm_policy"))
    suite.addTest(ApmClientTest("test_apm_delete_alarm_policy"))
    suite.addTest(ApmClientTest("test_apm_describe_alarm"))
    suite.addTest(ApmClientTest("test_apm_describe_alarm_metrics"))
    suite.addTest(ApmClientTest("test_apm_describe_alarm_policies"))
    suite.addTest(ApmClientTest("test_apm_describe_alarm_policy"))
    suite.addTest(ApmClientTest("test_apm_describe_alarms"))
    suite.addTest(ApmClientTest("test_apm_export_alarm_policies"))
    suite.addTest(ApmClientTest("test_apm_update_alarm_policy"))
    suite.addTest(ApmClientTest("test_apm_update_alarm_policy_action"))
    suite.addTest(ApmClientTest("test_apm_update_alarm_policy_state"))
    suite.addTest(ApmClientTest("test_bind_service_tag"))
    suite.addTest(ApmClientTest("test_compare_experiment_results"))
    suite.addTest(ApmClientTest("test_copy_dataset_records"))
    suite.addTest(ApmClientTest("test_create_agent_api"))
    suite.addTest(ApmClientTest("test_create_annotation_queue"))
    suite.addTest(ApmClientTest("test_create_dataset"))
    suite.addTest(ApmClientTest("test_create_dataset_records"))
    suite.addTest(ApmClientTest("test_create_evaluation_llm_api"))
    suite.addTest(ApmClientTest("test_create_evaluation_run"))
    suite.addTest(ApmClientTest("test_create_evaluation_strategy"))
    suite.addTest(ApmClientTest("test_create_evaluator"))
    suite.addTest(ApmClientTest("test_create_experiment_run"))
    suite.addTest(ApmClientTest("test_create_experiment_strategy"))
    suite.addTest(ApmClientTest("test_create_score_config"))
    suite.addTest(ApmClientTest("test_create_skill"))
    suite.addTest(ApmClientTest("test_delete_agent_api"))
    suite.addTest(ApmClientTest("test_delete_annotation_queue"))
    suite.addTest(ApmClientTest("test_delete_annotation_queue_items"))
    suite.addTest(ApmClientTest("test_delete_dataset"))
    suite.addTest(ApmClientTest("test_delete_dataset_records"))
    suite.addTest(ApmClientTest("test_delete_evaluation_llm_api"))
    suite.addTest(ApmClientTest("test_delete_evaluation_strategy"))
    suite.addTest(ApmClientTest("test_delete_evaluator"))
    suite.addTest(ApmClientTest("test_delete_experiment_runs"))
    suite.addTest(ApmClientTest("test_delete_experiment_strategy"))
    suite.addTest(ApmClientTest("test_delete_pipelines"))
    suite.addTest(ApmClientTest("test_delete_services"))
    suite.addTest(ApmClientTest("test_delete_skill"))
    suite.addTest(ApmClientTest("test_describe_agent_api"))
    suite.addTest(ApmClientTest("test_describe_agent_apis"))
    suite.addTest(ApmClientTest("test_describe_agent_metric_data"))
    suite.addTest(ApmClientTest("test_describe_annotation"))
    suite.addTest(ApmClientTest("test_describe_annotation_queue"))
    suite.addTest(ApmClientTest("test_describe_annotation_queue_annotators"))
    suite.addTest(ApmClientTest("test_describe_annotation_queue_items"))
    suite.addTest(ApmClientTest("test_describe_annotation_queues"))
    suite.addTest(ApmClientTest("test_describe_dataset"))
    suite.addTest(ApmClientTest("test_describe_dataset_records"))
    suite.addTest(ApmClientTest("test_describe_datasets"))
    suite.addTest(ApmClientTest("test_describe_datasource_schemas"))
    suite.addTest(ApmClientTest("test_describe_db_statement"))
    suite.addTest(ApmClientTest("test_describe_default_config"))
    suite.addTest(ApmClientTest("test_describe_dimension_values"))
    suite.addTest(ApmClientTest("test_describe_env"))
    suite.addTest(ApmClientTest("test_describe_evaluation_llm_api"))
    suite.addTest(ApmClientTest("test_describe_evaluation_llm_apis"))
    suite.addTest(ApmClientTest("test_describe_evaluation_result"))
    suite.addTest(ApmClientTest("test_describe_evaluation_result_groups"))
    suite.addTest(ApmClientTest("test_describe_evaluation_results"))
    suite.addTest(ApmClientTest("test_describe_evaluation_run"))
    suite.addTest(ApmClientTest("test_describe_evaluation_run_overview"))
    suite.addTest(ApmClientTest("test_describe_evaluation_runs"))
    suite.addTest(ApmClientTest("test_describe_evaluation_strategies"))
    suite.addTest(ApmClientTest("test_describe_evaluation_strategy"))
    suite.addTest(ApmClientTest("test_describe_evaluator"))
    suite.addTest(ApmClientTest("test_describe_evaluator_tags"))
    suite.addTest(ApmClientTest("test_describe_evaluators"))
    suite.addTest(ApmClientTest("test_describe_exceptions"))
    suite.addTest(ApmClientTest("test_describe_experiment_results"))
    suite.addTest(ApmClientTest("test_describe_experiment_results_statistics"))
    suite.addTest(ApmClientTest("test_describe_experiment_run"))
    suite.addTest(ApmClientTest("test_describe_experiment_runs"))
    suite.addTest(ApmClientTest("test_describe_experiment_strategies"))
    suite.addTest(ApmClientTest("test_describe_experiment_strategy"))
    suite.addTest(ApmClientTest("test_describe_experiment_strategy_statistics"))
    suite.addTest(ApmClientTest("test_describe_llm_dimension_values"))
    suite.addTest(ApmClientTest("test_describe_llm_metric_data"))
    suite.addTest(ApmClientTest("test_describe_llm_services"))
    suite.addTest(ApmClientTest("test_describe_llm_session"))
    suite.addTest(ApmClientTest("test_describe_llm_session_traces"))
    suite.addTest(ApmClientTest("test_describe_llm_sessions"))
    suite.addTest(ApmClientTest("test_describe_llm_sessions_statistics"))
    suite.addTest(ApmClientTest("test_describe_llm_spans"))
    suite.addTest(ApmClientTest("test_describe_llm_trace"))
    suite.addTest(ApmClientTest("test_describe_llm_traces"))
    suite.addTest(ApmClientTest("test_describe_llm_traces_statistics"))
    suite.addTest(ApmClientTest("test_describe_llm_users"))
    suite.addTest(ApmClientTest("test_describe_metric_data"))
    suite.addTest(ApmClientTest("test_describe_pipeline"))
    suite.addTest(ApmClientTest("test_describe_pipeline_stat"))
    suite.addTest(ApmClientTest("test_describe_pipelines"))
    suite.addTest(ApmClientTest("test_describe_retention_limit"))
    suite.addTest(ApmClientTest("test_describe_score_config"))
    suite.addTest(ApmClientTest("test_describe_score_configs"))
    suite.addTest(ApmClientTest("test_describe_service_config"))
    suite.addTest(ApmClientTest("test_describe_services_metrics"))
    suite.addTest(ApmClientTest("test_describe_services_names"))
    suite.addTest(ApmClientTest("test_describe_skill"))
    suite.addTest(ApmClientTest("test_describe_skills"))
    suite.addTest(ApmClientTest("test_describe_span_field_values"))
    suite.addTest(ApmClientTest("test_describe_spans"))
    suite.addTest(ApmClientTest("test_describe_topology"))
    suite.addTest(ApmClientTest("test_describe_trace"))
    suite.addTest(ApmClientTest("test_describe_trace_metric_data"))
    suite.addTest(ApmClientTest("test_describe_trajectories"))
    suite.addTest(ApmClientTest("test_describe_trajectory"))
    suite.addTest(ApmClientTest("test_describe_trajectory_pipeline"))
    suite.addTest(ApmClientTest("test_export_annotation_queue_items"))
    suite.addTest(ApmClientTest("test_export_compare_experiment_results"))
    suite.addTest(ApmClientTest("test_export_dataset_records"))
    suite.addTest(ApmClientTest("test_export_experiment_results"))
    suite.addTest(ApmClientTest("test_export_trajectories"))
    suite.addTest(ApmClientTest("test_preview_dataset_records"))
    suite.addTest(ApmClientTest("test_save_annotation"))
    suite.addTest(ApmClientTest("test_update_agent_api"))
    suite.addTest(ApmClientTest("test_update_annotation_queue"))
    suite.addTest(ApmClientTest("test_update_dataset"))
    suite.addTest(ApmClientTest("test_update_dataset_records"))
    suite.addTest(ApmClientTest("test_update_evaluation_llm_api"))
    suite.addTest(ApmClientTest("test_update_evaluation_run_status"))
    suite.addTest(ApmClientTest("test_update_evaluation_strategy"))
    suite.addTest(ApmClientTest("test_update_evaluator"))
    suite.addTest(ApmClientTest("test_update_experiment_run"))
    suite.addTest(ApmClientTest("test_update_experiment_run_statistics_delta"))
    suite.addTest(ApmClientTest("test_update_experiment_strategy"))
    suite.addTest(ApmClientTest("test_update_pipeline_state"))
    suite.addTest(ApmClientTest("test_update_score_config"))
    suite.addTest(ApmClientTest("test_update_service_config"))
    suite.addTest(ApmClientTest("test_update_skill"))
    suite.addTest(ApmClientTest("test_update_trajectory_pipeline_state"))
    suite.addTest(ApmClientTest("test_validate_evaluation_llm_api"))
    runner = unittest.TextTestRunner()
    runner.run(suite)
