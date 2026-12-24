"""
Example for aihc create_service method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_aihc.api.aihc_client import AihcClient
from baiducloud_python_sdk_aihc import models as aihc_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = AihcClient(bce_client_config)
        log = aihc_models.LogConf(persistent=False)

        pd_mode = aihc_models.PDMode(enable=False, arch="", role="")

        kv_cache = aihc_models.KVCache(enable=False)

        mig = aihc_models.MigConf(enable=False, card_label="", gpu_product="")
        misc = aihc_models.Misc(
            pod_labels=None,
            pod_annotations=None,
            grace_period_sec=0,
            fed_pods_per_ins=0,
            enable_rdma=False,
            pd_mode=pd_mode,
            kv_cache=kv_cache,
            mig=mig,
        )
        resource_pool = aihc_models.ResourcePoolConf(
            resource_pool_id="", queue_name="", resource_pool_type="", resource_pool_name=""
        )

        canary_strategy = aihc_models.CanaryStrategyConf(max_surge=0, max_unavailable=0)

        schedule = aihc_models.ScheduleConf(priority="")
        deploy = aihc_models.DeployConf(canary_strategy=canary_strategy, schedule=schedule)
        storage = aihc_models.StorageConf(shm_size=0, volumns=[])

        ai_gateway = aihc_models.AiGatewayConf(
            enable_auth=False, aigw_id="", aigw_name="", strategy="", version="", protocol=""
        )
        access = aihc_models.AccessConf(
            public_access=False,
            eip="",
            ai_gateway=ai_gateway,
            network_type="",
            blb_id="",
            service_labels=None,
            service_annotations=None,
        )

        time_based = aihc_models.TimeBasedScaleConf(enable=False, items=[])

        scale_indicators = aihc_models.ScaleIndicators(default_indicators=None, custom_indicators=None)
        metric_based = aihc_models.MetricBasedScaleConf(
            enable=False,
            min_instances=0,
            max_instances=0,
            scale_indicators=scale_indicators,
            scale_out_duration=0,
            scale_in_duration=0,
        )
        hpa = aihc_models.HPAConf(time_based=time_based, metric_based=metric_based)

        resource_spec = aihc_models.SchedResSpec(cpus=0, memory=0)

        pd_policy = aihc_models.PdSchedPolicy(prefill_policy="", decode_policy="")
        llm_scheduler = aihc_models.LlmSchedulerConf(
            enable=False, replicas=0, resource_spec=resource_spec, policy="", pd_policy=pd_policy, infer_engine=""
        )

        ins_pending_alert = aihc_models.InsPendingAlertConf(enable=False, duration_min=0)
        alert_conf = aihc_models.AlertConf(notify_rule_id="", ins_pending_alert=ins_pending_alert)
        request = aihc_models.CreateServiceRequest(
            resource_pool=resource_pool,
            name="",
            containers=[],
            access=access,
            client_token="",
            log=log,
            instance_count=0,
            misc=misc,
            deploy=deploy,
            accelerator_type="",
            workload_type="",
            storage=storage,
            hpa=hpa,
            llm_scheduler=llm_scheduler,
            alert_conf=alert_conf,
            group_name="",
            role_name="",
            description="",
        )
        res = client.create_service(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
