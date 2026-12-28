"""
Example for apm create_experiment_run method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_apm.api.apm_client import ApmClient
from baiducloud_python_sdk_apm import models as apm_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = ApmClient(bce_client_config)

        agent = apm_models.ExperimentAgent(id="", method="", headers=None, body="")

        model_parameters = apm_models.ExperimentModelParameters(
            temperature=0.0,
            top_p=0.0,
            presence_penalty=0.0,
            frequency_penalty=0.0,
            max_tokens=0,
            top_k=0,
            stop_sequences=[],
        )
        llm = apm_models.ExperimentLLM(id="", model_parameters=model_parameters, prompt_template=[])
        target = apm_models.ExperimentTarget(agent=agent, llm=llm)
        request = apm_models.CreateExperimentRunRequest(
            experiment_strategy_id="", name="", execute_type="", target=target
        )
        res = client.create_experiment_run(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
