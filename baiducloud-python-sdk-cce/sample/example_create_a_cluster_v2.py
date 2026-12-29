"""
Example for cce create_a_cluster_v2 method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_cce.api.cce_client import CceClient
from baiducloud_python_sdk_cce import models as cce_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = CceClient(bce_client_config)

        master_config = cce_models.MasterConfig(
            master_type="",
            cluster_ha=0,
            cluster_blbvpc_subnet_id="",
            managed_cluster_master_option=None,
            exposed_public=False,
        )

        container_network_config = cce_models.ContainerNetworkConfig(
            mode="",
            ip_version="",
            lb_service_vpc_subnet_id="",
            node_port_range_min=0,
            node_port_range_max=0,
            cluster_pod_cidr="",
            cluster_ip_service_cidr="",
            max_pods_per_node=0,
            kube_proxy_mode="",
        )

        k8s_custom_config = cce_models.K8SCustomConfig(kube_apiqps=0, kube_api_burst=0)
        cluster = cce_models.ClusterSpec(
            cluster_id="",
            cluster_name="",
            cluster_type="",
            description="",
            k8s_version="",
            runtime_type="",
            runtime_version="",
            vpc_id="",
            vpc_cidr="",
            vpc_cidripv6="",
            plugins=[],
            master_config=master_config,
            container_network_config=container_network_config,
            k8s_custom_config=k8s_custom_config,
            plugins_config="",
            forbid_delete=False,
            resource_charging_option=None,
            authenticate_mode="",
            tags=[],
        )
        options = cce_models.CreateClusterOptions(skip_network_check=False)
        request = cce_models.CreateAClusterV2Request(cluster=cluster, options=options, masters=[], nodes=[])
        res = client.create_a_cluster_v2(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
