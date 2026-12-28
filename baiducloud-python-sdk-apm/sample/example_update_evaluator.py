"""
Example for apm update_evaluator method.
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

        code = apm_models.EvalCode(language="", source="", timeout_seconds=0)

        score = apm_models.EvalScoreField(data_type="", min=0.0, max=0.0, enum_values=[], multi_select=False, rule="")
        judgement = apm_models.EvalJudgementRequest(prompt="", skill_ids=[], code=code, score=score)
        request = apm_models.UpdateEvaluatorRequest(
            id="", method="", judgement=judgement, name="", description="", tags=[], granules=[]
        )
        res = client.update_evaluator(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
