import unittest

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_kms.api.kms_client import KmsClient
from baiducloud_python_sdk_kms import models as kms_models


class KmsClientTest(unittest.TestCase):
    """KmsClient unit test stubs"""

    def setUp(self):
        """
        set up
        """
        HOST = b''
        AK = b''
        SK = b''

        # ==== AK/SK 鉴权 ====
        config = BceClientConfiguration(credentials=BceCredentials(AK, SK), endpoint=HOST)

        self.client = KmsClient(config)

    def tearDown(self):
        """
        tear down
        """
        self.the_client = None

    def test_calculate_digest(self):
        self.client.calculate_digest(kms_models.CalculateDigestRequest())

    def test_cancel_key_deletion(self):
        self.client.cancel_key_deletion(kms_models.CancelKeyDeletionRequest())

    def test_create_key(self):
        self.client.create_key(kms_models.CreateKeyRequest())

    def test_create_secret(self):
        self.client.create_secret(kms_models.CreateSecretRequest())

    def test_decrypt(self):
        self.client.decrypt(kms_models.DecryptRequest())

    def test_describe_key(self):
        self.client.describe_key(kms_models.DescribeKeyRequest())

    def test_disable_key(self):
        self.client.disable_key(kms_models.DisableKeyRequest())

    def test_enable_key(self):
        self.client.enable_key(kms_models.EnableKeyRequest())

    def test_enable_rotation(self):
        self.client.enable_rotation(kms_models.EnableRotationRequest())

    def test_encrypt(self):
        self.client.encrypt(kms_models.EncryptRequest())

    def test_generate_data_key(self):
        self.client.generate_data_key(kms_models.GenerateDataKeyRequest())

    def test_get_parameters_for_import(self):
        self.client.get_parameters_for_import(kms_models.GetParametersForImportRequest())

    def test_get_secret_info(self):
        self.client.get_secret_info(kms_models.GetSecretInfoRequest())

    def test_get_secret_value(self):
        self.client.get_secret_value(kms_models.GetSecretValueRequest())

    def test_import_asymmetric_key(self):
        self.client.import_asymmetric_key(kms_models.ImportAsymmetricKeyRequest())

    def test_import_key(self):
        self.client.import_key(kms_models.ImportKeyRequest())

    def test_list_secrets(self):
        self.client.list_secrets(kms_models.ListSecretsRequest())

    def test_put_secret_value(self):
        self.client.put_secret_value(kms_models.PutSecretValueRequest())

    def test_schedule_key_deletion(self):
        self.client.schedule_key_deletion(kms_models.ScheduleKeyDeletionRequest())

    def test_sign(self):
        self.client.sign(kms_models.SignRequest())

    def test_verify(self):
        self.client.verify(kms_models.VerifyRequest())


if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(KmsClientTest("test_calculate_digest"))
    suite.addTest(KmsClientTest("test_cancel_key_deletion"))
    suite.addTest(KmsClientTest("test_create_key"))
    suite.addTest(KmsClientTest("test_create_secret"))
    suite.addTest(KmsClientTest("test_decrypt"))
    suite.addTest(KmsClientTest("test_describe_key"))
    suite.addTest(KmsClientTest("test_disable_key"))
    suite.addTest(KmsClientTest("test_enable_key"))
    suite.addTest(KmsClientTest("test_enable_rotation"))
    suite.addTest(KmsClientTest("test_encrypt"))
    suite.addTest(KmsClientTest("test_generate_data_key"))
    suite.addTest(KmsClientTest("test_get_parameters_for_import"))
    suite.addTest(KmsClientTest("test_get_secret_info"))
    suite.addTest(KmsClientTest("test_get_secret_value"))
    suite.addTest(KmsClientTest("test_import_asymmetric_key"))
    suite.addTest(KmsClientTest("test_import_key"))
    suite.addTest(KmsClientTest("test_list_secrets"))
    suite.addTest(KmsClientTest("test_put_secret_value"))
    suite.addTest(KmsClientTest("test_schedule_key_deletion"))
    suite.addTest(KmsClientTest("test_sign"))
    suite.addTest(KmsClientTest("test_verify"))
    runner = unittest.TextTestRunner()
    runner.run(suite)
