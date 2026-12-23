"""KMS requests through the SDK's HTTP stack. No cloud account is required."""

import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_core.exception import BceHttpClientError
from baiducloud_python_sdk_core.retry.retry_policy import NoRetryPolicy

from baiducloud_python_sdk_kms import models
from baiducloud_python_sdk_kms.api.kms_client import KmsClient


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))
        self.server.received.append((self.path, self.headers, body))
        self.send_response(self.server.status)
        self.send_header("Content-Type", "application/json")
        self.send_header("x-bce-request-id", "header-id")
        self.send_header("Content-Length", str(len(self.server.reply)))
        self.end_headers()
        self.wfile.write(self.server.reply)


class KmsClientTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, args=(0.01,), daemon=True)
        cls.thread.start()
        cls.client = KmsClient(
            BceClientConfiguration(
                endpoint="http://127.0.0.1:%d" % cls.server.server_port,
                credentials=BceCredentials("fixture", "synthetic"),
                retry_policy=NoRetryPolicy(),
                connection_timeout_in_mills=3000,
            )
        )

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def setUp(self):
        self.server.received = []
        self.server.status = 200
        self.server.reply = b""

    def check_call(self, method, request, action, expected, reply=None):
        if reply is not None:
            self.server.reply = json.dumps(reply).encode()
        response = method(request)
        self.assertEqual(len(self.server.received), 1)
        path, headers, body = self.server.received[0]
        prefix = "/ssm" if "Secret" in action else "/"
        self.assertEqual(path, prefix + "?action=" + action)
        self.assertTrue(headers["Authorization"].startswith("bce-auth-v1/fixture/"))
        self.assertEqual(headers.get_content_type(), "application/json")
        self.assertEqual(json.loads(body), expected)
        self.assertEqual(response.metadata["x-bce-request-id"], "header-id")
        if reply is not None:
            self.assertIsInstance(response, getattr(models, action + "Response"))
            actual = response.to_dict()
            actual.pop("metadata")
            self.assertEqual(actual, reply)
        return response

    def test_default_endpoint(self):
        config = BceClientConfiguration()
        sdk = KmsClient(config)
        self.assertEqual(sdk.config.endpoint, b"https://bkm.bj.baidubce.com")
        self.assertEqual(sdk.config.protocol.name, "https")
        self.assertIsNone(config.endpoint)
        self.assertIsNone(config.protocol)

    def test_create_key(self):
        req = models.CreateKeyRequest("AES_256", "HSM", "BAIDU_KMS", description="测试")
        body = {"keySpec": "AES_256", "protectedBy": "HSM", "origin": "BAIDU_KMS", "description": "测试"}
        result = self.check_call(self.client.create_key, req, "CreateKey", body, {"keyMetadata": {"keyId": "k"}})
        self.assertEqual(result.key_metadata.key_id, "k")

    def test_describe_key(self):
        metadata = {
            "keyId": "k",
            "keyState": "enabled",
            "rotateCycle": 30,
            "deletionDate": "2027-01-01T00:00:00Z",
            "nextRotateTime": "2027-02-01T00:00:00Z",
        }
        result = self.check_call(
            self.client.describe_key,
            models.DescribeKeyRequest("k"),
            "DescribeKey",
            {"keyId": "k"},
            {"keyMetadata": metadata},
        )
        self.assertEqual(result.key_metadata.rotate_cycle, 30)

    def test_disable_key(self):
        self.check_call(self.client.disable_key, models.DisableKeyRequest("k"), "DisableKey", {"keyId": "k"})

    def test_enable_key(self):
        self.check_call(self.client.enable_key, models.EnableKeyRequest("k"), "EnableKey", {"keyId": "k"})

    def test_enable_rotation(self):
        self.check_call(
            self.client.enable_rotation,
            models.EnableRotationRequest("k", 0),
            "EnableRotation",
            {"keyId": "k", "rotateCycle": 0},
            {"success": 1},
        )

    def test_schedule_key_deletion(self):
        self.check_call(
            self.client.schedule_key_deletion,
            models.ScheduleKeyDeletionRequest("k", 7),
            "ScheduleKeyDeletion",
            {"keyId": "k", "pendingWindowInDays": 7},
            {"keyId": "k", "deletionDate": "2027-01-01T00:00:00Z"},
        )

    def test_cancel_key_deletion(self):
        self.check_call(
            self.client.cancel_key_deletion,
            models.CancelKeyDeletionRequest("k"),
            "CancelKeyDeletion",
            {"keyId": "k"},
        )

    def test_encrypt(self):
        self.check_call(
            self.client.encrypt,
            models.EncryptRequest("k", "YQ==", "GCM"),
            "Encrypt",
            {"keyId": "k", "plaintext": "YQ==", "algorithmMode": "GCM"},
            {"keyId": "k", "ciphertext": "Yg=="},
        )

    def test_decrypt(self):
        self.check_call(
            self.client.decrypt,
            models.DecryptRequest("k", "Yg=="),
            "Decrypt",
            {"keyId": "k", "ciphertext": "Yg=="},
            {"keyId": "k", "plaintext": "YQ=="},
        )

    def test_generate_data_key(self):
        self.check_call(
            self.client.generate_data_key,
            models.GenerateDataKeyRequest("k", number_of_bytes=32),
            "GenerateDataKey",
            {"keyId": "k", "numberOfBytes": 32},
            {"keyId": "k", "plaintext": "YQ==", "ciphertext": "Yg=="},
        )

    def test_calculate_digest(self):
        req = models.CalculateDigestRequest("k", "YQ==", "SM3", 1, 1)
        self.check_call(
            self.client.calculate_digest,
            req,
            "CalculateDigest",
            {"keyId": "k", "message": "YQ==", "algorithm": "SM3", "messageNum": 1, "messageSum": 1},
            {"keyId": "k", "digest": "ZA==", "hashContextIn": ""},
        )

    def test_sign(self):
        self.check_call(
            self.client.sign,
            models.SignRequest("k", "SM2DSA", "YQ=="),
            "Sign",
            {"keyId": "k", "algorithm": "SM2DSA", "message": "YQ=="},
            {"keyId": "k", "signature": "c2ln", "keyVersion": "1"},
        )

    def test_verify(self):
        req = models.VerifyRequest("k", "SM2DSA", "c2ln", "YQ==")
        result = self.check_call(
            self.client.verify,
            req,
            "Verify",
            {"keyId": "k", "algorithm": "SM2DSA", "signature": "c2ln", "message": "YQ=="},
            {"keyId": "k", "signatureValid": False},
        )
        self.assertIs(result.signature_valid, False)

    def test_get_parameters_for_import(self):
        req = models.GetParametersForImportRequest("k", "RSAES_PKCS1_V1_5", "RSA_2048")
        self.check_call(
            self.client.get_parameters_for_import,
            req,
            "GetParametersForImport",
            {"keyId": "k", "wrappingAlgorithm": "RSAES_PKCS1_V1_5", "wrappingKeySpec": "RSA_2048"},
            {"keyId": "k", "importToken": "token", "publicKey": "YQ=="},
        )

    def test_import_key(self):
        self.check_call(
            self.client.import_key,
            models.ImportKeyRequest("k", "token", "YQ=="),
            "ImportKey",
            {"keyId": "k", "importToken": "token", "encryptedKey": "YQ=="},
        )

    def test_import_asymmetric_key(self):
        sm2 = {"publicKeyDer": "YQ==", "encryptedPrivateKey": "Yg=="}
        req = models.ImportAsymmetricKeyRequest("k", "token", "Yw==", encrypted_sm2_key=sm2)
        self.check_call(
            self.client.import_asymmetric_key,
            req,
            "ImportAsymmetricKey",
            {"keyId": "k", "importToken": "token", "encryptedKeyEncryptionKey": "Yw==", "encryptedSm2Key": sm2},
        )

    def test_create_secret(self):
        req = models.CreateSecretRequest("/kms/general/test", "Generic", "example", rotate_enable=False)
        self.check_call(
            self.client.create_secret,
            req,
            "CreateSecret",
            {
                "SecreteName": "/kms/general/test",
                "SecretType": "Generic",
                "SecretData": "example",
                "RotateEnable": False,
            },
            {"SecretId": "s", "Success": True},
        )

    def test_list_secrets(self):
        filters = [{"keywordType": "SecretType", "keyword": ["Generic"]}]
        req = models.ListSecretsRequest(page_no=1, page_size=5, filters=filters)
        result = self.check_call(
            self.client.list_secrets,
            req,
            "ListSecrets",
            {"pageNo": 1, "pageSize": 5, "filters": filters},
            {"pageNumber": 1, "pageSize": 5, "totalCount": 1, "secretsList": [{"SecretId": "s"}]},
        )
        self.assertEqual(result.secrets_list[0]["SecretId"], "s")
        self.assertEqual(
            models.ListSecretsRequest(filters_keyword_type="SecretType", filters_keyword=["Generic"]).filters,
            filters,
        )

    def test_get_secret_info(self):
        self.check_call(
            self.client.get_secret_info,
            models.GetSecretInfoRequest("s"),
            "GetSecretInfo",
            {"SecretId": "s"},
            {"SecretId": "s", "GenericSecretList": [{"version": "v1"}]},
        )

    def test_get_secret_value(self):
        self.check_call(
            self.client.get_secret_value,
            models.GetSecretValueRequest("s", "v1"),
            "GetSecretValue",
            {"SecretId": "s", "SecretVersion": "v1"},
            {"SecretId": "s", "SecretGenericData": "example"},
        )

    def test_put_secret_value(self):
        self.check_call(
            self.client.put_secret_value,
            models.PutSecretValueRequest("s", "v2", "example"),
            "PutSecretValue",
            {"SecretId": "s", "SecretVersion": "v2", "SecretData": "example"},
            {"SecretId": "s", "Success": True},
        )

    def test_managed_secrets(self):
        bcc = {"UserName": "fixture", "FingerPrint": "test"}
        for value in (bcc, [bcc]):
            result = models.GetSecretValueResponse().from_dict({"SecretBccData": value})
            self.assertEqual(result.secret_bcc_data[0].user_name, "fixture")
            self.assertEqual(result.to_dict()["SecretBccData"], [bcc])
        result = models.GetSecretValueResponse().from_dict({"SecretRdsData": [{"Account": "test"}]})
        self.assertEqual(result.secret_rds_data[0].account, "test")

    def test_service_error(self):
        self.server.status = 400
        for body_id in (None, "body-id"):
            payload = {"Code": "NoRecord", "Message": "not found"}
            if body_id:
                payload["requestId"] = body_id
            self.server.reply = json.dumps(payload).encode()
            with self.assertRaises(BceHttpClientError) as error:
                self.client.get_secret_info(models.GetSecretInfoRequest("s"))
            self.assertEqual(error.exception.status_code, 400)
            self.assertEqual(error.exception.code, "NoRecord")
            self.assertEqual(error.exception.request_id, body_id or "header-id")

    def test_malformed_response(self):
        self.server.reply = b'{"keyMetadata":'
        with self.assertRaises(BceHttpClientError) as error:
            self.client.describe_key(models.DescribeKeyRequest("k"))
        self.assertIsInstance(error.exception.last_error, ValueError)


if __name__ == "__main__":
    unittest.main()
