import unittest

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_nds.api.nds_client import NdsClient
from baiducloud_python_sdk_nds import models as nds_models


class NdsClientTest(unittest.TestCase):
    """NdsClient unit test stubs"""

    def setUp(self):
        """
        set up
        """
        HOST = b''
        AK = b''
        SK = b''

        # ==== AK/SK 鉴权 ====
        config = BceClientConfiguration(credentials=BceCredentials(AK, SK), endpoint=HOST)

        self.client = NdsClient(config)

    def tearDown(self):
        """
        tear down
        """
        self.the_client = None

    def test_create_analysis_path(self):
        self.client.create_analysis_path(nds_models.CreateAnalysisPathRequest())

    def test_create_diagnose(self):
        self.client.create_diagnose(nds_models.CreateDiagnoseRequest())

    def test_delete_analysis_path(self):
        self.client.delete_analysis_path(nds_models.DeleteAnalysisPathRequest())

    def test_delete_analysis_report(self):
        self.client.delete_analysis_report(nds_models.DeleteAnalysisReportRequest())

    def test_get_analysis_report(self):
        self.client.get_analysis_report(nds_models.GetAnalysisReportRequest())

    def test_get_diagnosis_detail(self):
        self.client.get_diagnosis_detail(nds_models.GetDiagnosisDetailRequest())

    def test_list_diagnosis(self):
        self.client.list_diagnosis(nds_models.ListDiagnosisRequest())

    def test_list_history_diagnosis(self):
        self.client.list_history_diagnosis(nds_models.ListHistoryDiagnosisRequest())

    def test_start_analysis(self):
        self.client.start_analysis(nds_models.StartAnalysisRequest())


if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(NdsClientTest("test_create_analysis_path"))
    suite.addTest(NdsClientTest("test_create_diagnose"))
    suite.addTest(NdsClientTest("test_delete_analysis_path"))
    suite.addTest(NdsClientTest("test_delete_analysis_report"))
    suite.addTest(NdsClientTest("test_get_analysis_report"))
    suite.addTest(NdsClientTest("test_get_diagnosis_detail"))
    suite.addTest(NdsClientTest("test_list_diagnosis"))
    suite.addTest(NdsClientTest("test_list_history_diagnosis"))
    suite.addTest(NdsClientTest("test_start_analysis"))
    runner = unittest.TextTestRunner()
    runner.run(suite)
