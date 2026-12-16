import unittest

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_mongodb.api.mongodb_client import MongodbClient
from baiducloud_python_sdk_mongodb import models as mongodb_models


class MongodbClientTest(unittest.TestCase):
    """MongodbClient unit test stubs"""

    def setUp(self):
        """
        set up
        """
        HOST = b''
        AK = b''
        SK = b''

        # ==== AK/SK 鉴权 ====
        config = BceClientConfiguration(credentials=BceCredentials(AK, SK), endpoint=HOST)

        self.client = MongodbClient(config)

    def tearDown(self):
        """
        tear down
        """
        self.the_client = None

    def test_add_read_only_nodes_to_replica_set_instances(self):
        self.client.add_read_only_nodes_to_replica_set_instances(
            mongodb_models.AddReadOnlyNodesToReplicaSetInstancesRequest()
        )

    def test_add_shard_set_instance_component(self):
        self.client.add_shard_set_instance_component(mongodb_models.AddShardSetInstanceComponentRequest())

    def test_apply_for_internal_network_access_to_shard_and_config_server_components(self):
        self.client.apply_for_internal_network_access_to_shard_and_config_server_components(
            mongodb_models.ApplyForInternalNetworkAccessToShardAndConfigServerComponentsRequest()
        )

    def test_apply_parameter_templates_to_instances(self):
        self.client.apply_parameter_templates_to_instances(mongodb_models.ApplyParameterTemplatesToInstancesRequest())

    def test_billing_service_suspension(self):
        self.client.billing_service_suspension(mongodb_models.BillingServiceSuspensionRequest())

    def test_bind_unbind_tags(self):
        self.client.bind_unbind_tags(mongodb_models.BindUnbindTagsRequest())

    def test_change_account_password(self):
        self.client.change_account_password(mongodb_models.ChangeAccountPasswordRequest())

    def test_change_backup_notes(self):
        self.client.change_backup_notes(mongodb_models.ChangeBackupNotesRequest())

    def test_change_backup_strategy(self):
        self.client.change_backup_strategy(mongodb_models.ChangeBackupStrategyRequest())

    def test_change_instance_name(self):
        self.client.change_instance_name(mongodb_models.ChangeInstanceNameRequest())

    def test_change_shard_instance_configuration(self):
        self.client.change_shard_instance_configuration(mongodb_models.ChangeShardInstanceConfigurationRequest())

    def test_change_the_instance_component_name_of_the_shard_set(self):
        self.client.change_the_instance_component_name_of_the_shard_set(
            mongodb_models.ChangeTheInstanceComponentNameOfTheShardSetRequest()
        )

    def test_change_the_instance_configuration_of_the_replica_set(self):
        self.client.change_the_instance_configuration_of_the_replica_set(
            mongodb_models.ChangeTheInstanceConfigurationOfTheReplicaSetRequest()
        )

    def test_check_the_whitelist(self):
        self.client.check_the_whitelist(mongodb_models.CheckTheWhitelistRequest())

    def test_create_a_replica_set_instance(self):
        self.client.create_a_replica_set_instance(mongodb_models.CreateAReplicaSetInstanceRequest())

    def test_create_backup(self):
        self.client.create_backup(mongodb_models.CreateBackupRequest())

    def test_create_custom_parameter_template(self):
        self.client.create_custom_parameter_template(mongodb_models.CreateCustomParameterTemplateRequest())

    def test_create_shard_set_instance(self):
        self.client.create_shard_set_instance(mongodb_models.CreateShardSetInstanceRequest())

    def test_create_user(self):
        self.client.create_user(mongodb_models.CreateUserRequest())

    def test_create_user_database(self):
        self.client.create_user_database(mongodb_models.CreateUserDatabaseRequest())

    def test_create_whitelist_grouping(self):
        self.client.create_whitelist_grouping(mongodb_models.CreateWhitelistGroupingRequest())

    def test_delete_backup(self):
        self.client.delete_backup(mongodb_models.DeleteBackupRequest())

    def test_delete_custom_parameter_template(self):
        self.client.delete_custom_parameter_template(mongodb_models.DeleteCustomParameterTemplateRequest())

    def test_delete_user(self):
        self.client.delete_user(mongodb_models.DeleteUserRequest())

    def test_delete_user_database(self):
        self.client.delete_user_database(mongodb_models.DeleteUserDatabaseRequest())

    def test_delete_whitelist_grouping(self):
        self.client.delete_whitelist_grouping(mongodb_models.DeleteWhitelistGroupingRequest())

    def test_enable_audit_log_service(self):
        self.client.enable_audit_log_service(mongodb_models.EnableAuditLogServiceRequest())

    def test_get_read_only_node_list(self):
        self.client.get_read_only_node_list(mongodb_models.GetReadOnlyNodeListRequest())

    def test_master_slave_switching_of_replica_set_instances(self):
        self.client.master_slave_switching_of_replica_set_instances(
            mongodb_models.MasterSlaveSwitchingOfReplicaSetInstancesRequest()
        )

    def test_master_slave_switching_of_shard_instance_components(self):
        self.client.master_slave_switching_of_shard_instance_components(
            mongodb_models.MasterSlaveSwitchingOfShardInstanceComponentsRequest()
        )

    def test_migration_of_availability_zone(self):
        self.client.migration_of_availability_zone(mongodb_models.MigrationOfAvailabilityZoneRequest())

    def test_minor_version_upgrade(self):
        self.client.minor_version_upgrade(mongodb_models.MinorVersionUpgradeRequest())

    def test_modify_security_group_bind_or_unbind(self):
        self.client.modify_security_group_bind_or_unbind(mongodb_models.ModifySecurityGroupBindOrUnbindRequest())

    def test_obtain_recoverable_time_intervals(self):
        self.client.obtain_recoverable_time_intervals(mongodb_models.ObtainRecoverableTimeIntervalsRequest())

    def test_open_operation_log(self):
        self.client.open_operation_log(mongodb_models.OpenOperationLogRequest())

    def test_put_a_single_instance_into_the_recycle_bin(self):
        self.client.put_a_single_instance_into_the_recycle_bin(
            mongodb_models.PutASingleInstanceIntoTheRecycleBinRequest()
        )

    def test_put_multiple_instances_into_the_recycle_bin(self):
        self.client.put_multiple_instances_into_the_recycle_bin(
            mongodb_models.PutMultipleInstancesIntoTheRecycleBinRequest()
        )

    def test_query_audit_log_records(self):
        self.client.query_audit_log_records(mongodb_models.QueryAuditLogRecordsRequest())

    def test_query_backup_details(self):
        self.client.query_backup_details(mongodb_models.QueryBackupDetailsRequest())

    def test_query_backup_list(self):
        self.client.query_backup_list(mongodb_models.QueryBackupListRequest())

    def test_query_backup_strategy(self):
        self.client.query_backup_strategy(mongodb_models.QueryBackupStrategyRequest())

    def test_query_error_logs(self):
        self.client.query_error_logs(mongodb_models.QueryErrorLogsRequest())

    def test_query_instance_details(self):
        self.client.query_instance_details(mongodb_models.QueryInstanceDetailsRequest())

    def test_query_instance_list(self):
        self.client.query_instance_list(mongodb_models.QueryInstanceListRequest())

    def test_query_parameter_template_application_records(self):
        self.client.query_parameter_template_application_records(
            mongodb_models.QueryParameterTemplateApplicationRecordsRequest()
        )

    def test_query_parameter_template_details(self):
        self.client.query_parameter_template_details(mongodb_models.QueryParameterTemplateDetailsRequest())

    def test_query_parameter_template_list(self):
        self.client.query_parameter_template_list(mongodb_models.QueryParameterTemplateListRequest())

    def test_query_region(self):
        self.client.query_region()

    def test_query_the_list_of_running_logs(self):
        self.client.query_the_list_of_running_logs(mongodb_models.QueryTheListOfRunningLogsRequest())

    def test_query_the_security_group_list_in_the_whitelist(self):
        self.client.query_the_security_group_list_in_the_whitelist(
            mongodb_models.QueryTheSecurityGroupListInTheWhitelistRequest()
        )

    def test_query_the_whitelist_grouping_list(self):
        self.client.query_the_whitelist_grouping_list(mongodb_models.QueryTheWhitelistGroupingListRequest())

    def test_remove_from_recycle_bin(self):
        self.client.remove_from_recycle_bin(mongodb_models.RemoveFromRecycleBinRequest())

    def test_remove_from_whitelist(self):
        self.client.remove_from_whitelist(mongodb_models.RemoveFromWhitelistRequest())

    def test_restart_a_single_instance(self):
        self.client.restart_a_single_instance(mongodb_models.RestartASingleInstanceRequest())

    def test_restart_multiple_instances(self):
        self.client.restart_multiple_instances(mongodb_models.RestartMultipleInstancesRequest())

    def test_restart_the_shard_instance_component(self):
        self.client.restart_the_shard_instance_component(mongodb_models.RestartTheShardInstanceComponentRequest())

    def test_restore_from_recycle_bin(self):
        self.client.restore_from_recycle_bin(mongodb_models.RestoreFromRecycleBinRequest())

    def test_restore_the_database_table_to_a_new_instance(self):
        self.client.restore_the_database_table_to_a_new_instance(
            mongodb_models.RestoreTheDatabaseTableToANewInstanceRequest()
        )

    def test_restore_the_database_table_to_the_original_instance(self):
        self.client.restore_the_database_table_to_the_original_instance()

    def test_shut_down_the_audit_log_service(self):
        self.client.shut_down_the_audit_log_service(mongodb_models.ShutDownTheAuditLogServiceRequest())

    def test_start_service_after_billing_shutdown(self):
        self.client.start_service_after_billing_shutdown(mongodb_models.StartServiceAfterBillingShutdownRequest())

    def test_update_custom_parameter_template(self):
        self.client.update_custom_parameter_template(mongodb_models.UpdateCustomParameterTemplateRequest())

    def test_update_tag_binding_relationship(self):
        self.client.update_tag_binding_relationship(mongodb_models.UpdateTagBindingRelationshipRequest())

    def test_update_user_permissions(self):
        self.client.update_user_permissions(mongodb_models.UpdateUserPermissionsRequest())

    def test_update_whitelist_grouping(self):
        self.client.update_whitelist_grouping(mongodb_models.UpdateWhitelistGroupingRequest())

    def test_view_user_database_list(self):
        self.client.view_user_database_list(mongodb_models.ViewUserDatabaseListRequest())

    def test_view_user_list(self):
        self.client.view_user_list(mongodb_models.ViewUserListRequest())

    def test_whitelist_addition(self):
        self.client.whitelist_addition(mongodb_models.WhitelistAdditionRequest())


if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(MongodbClientTest("test_add_read_only_nodes_to_replica_set_instances"))
    suite.addTest(MongodbClientTest("test_add_shard_set_instance_component"))
    suite.addTest(MongodbClientTest("test_apply_for_internal_network_access_to_shard_and_config_server_components"))
    suite.addTest(MongodbClientTest("test_apply_parameter_templates_to_instances"))
    suite.addTest(MongodbClientTest("test_billing_service_suspension"))
    suite.addTest(MongodbClientTest("test_bind_unbind_tags"))
    suite.addTest(MongodbClientTest("test_change_account_password"))
    suite.addTest(MongodbClientTest("test_change_backup_notes"))
    suite.addTest(MongodbClientTest("test_change_backup_strategy"))
    suite.addTest(MongodbClientTest("test_change_instance_name"))
    suite.addTest(MongodbClientTest("test_change_shard_instance_configuration"))
    suite.addTest(MongodbClientTest("test_change_the_instance_component_name_of_the_shard_set"))
    suite.addTest(MongodbClientTest("test_change_the_instance_configuration_of_the_replica_set"))
    suite.addTest(MongodbClientTest("test_check_the_whitelist"))
    suite.addTest(MongodbClientTest("test_create_a_replica_set_instance"))
    suite.addTest(MongodbClientTest("test_create_backup"))
    suite.addTest(MongodbClientTest("test_create_custom_parameter_template"))
    suite.addTest(MongodbClientTest("test_create_shard_set_instance"))
    suite.addTest(MongodbClientTest("test_create_user"))
    suite.addTest(MongodbClientTest("test_create_user_database"))
    suite.addTest(MongodbClientTest("test_create_whitelist_grouping"))
    suite.addTest(MongodbClientTest("test_delete_backup"))
    suite.addTest(MongodbClientTest("test_delete_custom_parameter_template"))
    suite.addTest(MongodbClientTest("test_delete_user"))
    suite.addTest(MongodbClientTest("test_delete_user_database"))
    suite.addTest(MongodbClientTest("test_delete_whitelist_grouping"))
    suite.addTest(MongodbClientTest("test_enable_audit_log_service"))
    suite.addTest(MongodbClientTest("test_get_read_only_node_list"))
    suite.addTest(MongodbClientTest("test_master_slave_switching_of_replica_set_instances"))
    suite.addTest(MongodbClientTest("test_master_slave_switching_of_shard_instance_components"))
    suite.addTest(MongodbClientTest("test_migration_of_availability_zone"))
    suite.addTest(MongodbClientTest("test_minor_version_upgrade"))
    suite.addTest(MongodbClientTest("test_modify_security_group_bind_or_unbind"))
    suite.addTest(MongodbClientTest("test_obtain_recoverable_time_intervals"))
    suite.addTest(MongodbClientTest("test_open_operation_log"))
    suite.addTest(MongodbClientTest("test_put_a_single_instance_into_the_recycle_bin"))
    suite.addTest(MongodbClientTest("test_put_multiple_instances_into_the_recycle_bin"))
    suite.addTest(MongodbClientTest("test_query_audit_log_records"))
    suite.addTest(MongodbClientTest("test_query_backup_details"))
    suite.addTest(MongodbClientTest("test_query_backup_list"))
    suite.addTest(MongodbClientTest("test_query_backup_strategy"))
    suite.addTest(MongodbClientTest("test_query_error_logs"))
    suite.addTest(MongodbClientTest("test_query_instance_details"))
    suite.addTest(MongodbClientTest("test_query_instance_list"))
    suite.addTest(MongodbClientTest("test_query_parameter_template_application_records"))
    suite.addTest(MongodbClientTest("test_query_parameter_template_details"))
    suite.addTest(MongodbClientTest("test_query_parameter_template_list"))
    suite.addTest(MongodbClientTest("test_query_region"))
    suite.addTest(MongodbClientTest("test_query_the_list_of_running_logs"))
    suite.addTest(MongodbClientTest("test_query_the_security_group_list_in_the_whitelist"))
    suite.addTest(MongodbClientTest("test_query_the_whitelist_grouping_list"))
    suite.addTest(MongodbClientTest("test_remove_from_recycle_bin"))
    suite.addTest(MongodbClientTest("test_remove_from_whitelist"))
    suite.addTest(MongodbClientTest("test_restart_a_single_instance"))
    suite.addTest(MongodbClientTest("test_restart_multiple_instances"))
    suite.addTest(MongodbClientTest("test_restart_the_shard_instance_component"))
    suite.addTest(MongodbClientTest("test_restore_from_recycle_bin"))
    suite.addTest(MongodbClientTest("test_restore_the_database_table_to_a_new_instance"))
    suite.addTest(MongodbClientTest("test_restore_the_database_table_to_the_original_instance"))
    suite.addTest(MongodbClientTest("test_shut_down_the_audit_log_service"))
    suite.addTest(MongodbClientTest("test_start_service_after_billing_shutdown"))
    suite.addTest(MongodbClientTest("test_update_custom_parameter_template"))
    suite.addTest(MongodbClientTest("test_update_tag_binding_relationship"))
    suite.addTest(MongodbClientTest("test_update_user_permissions"))
    suite.addTest(MongodbClientTest("test_update_whitelist_grouping"))
    suite.addTest(MongodbClientTest("test_view_user_database_list"))
    suite.addTest(MongodbClientTest("test_view_user_list"))
    suite.addTest(MongodbClientTest("test_whitelist_addition"))
    runner = unittest.TextTestRunner()
    runner.run(suite)
