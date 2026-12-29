import unittest

MODEL_AVAILABLE=True
API_KEY_AVAILABLE = False

class TestInterviewTool(unittest.TestCase):

    @unittest.skip("Resume processing feature is not ready")
    def test_resume_processing(self):
        self.assertEqual("processed","processed")

    def test_user_registration(self):
        self.assertEqual(19+10,29)

    @unittest.skipIf(
        not API_KEY_AVAILABLE,
        "OpenAI API key is not configured"
    )
    def test_openai_api(self):
        self.assertTrue(API_KEY_AVAILABLE)

    @unittest.skipUnless(
        MODEL_AVAILABLE,
        "ML model is not available"
    )
    def test_model_prediction(self):
        prediction = 1
        self.assertEqual(prediction, 1)

if __name__ =="__main__":
    unittest.main()