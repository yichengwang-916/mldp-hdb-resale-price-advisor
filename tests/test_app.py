import unittest

from streamlit.testing.v1 import AppTest


class StreamlitAppTests(unittest.TestCase):
    def test_blank_form_shows_user_facing_validation(self):
        app = AppTest.from_file("app.py").run(timeout=45)
        self.assertEqual(len(app.exception), 0)
        self.assertTrue(
            any(
                "Leave it at 0 to skip the comparison" in item.value
                for item in app.caption
            )
        )
        app.button[0].click().run(timeout=45)
        self.assertEqual(len(app.exception), 0)
        self.assertGreaterEqual(len(app.error), 1)
        self.assertIn("Please select", app.error[0].value)

    def test_completed_form_produces_prediction(self):
        app = AppTest.from_file("app.py").run(timeout=45)
        app.selectbox[0].select("BEDOK")
        app.selectbox[1].select("4 ROOM")
        app.selectbox[2].select("07 TO 09")
        app.selectbox[3].select("Model A")
        app.number_input[0].set_value(92.0)
        app.slider[0].set_value(72)
        app.number_input[1].set_value(550_000)
        app.button[0].click().run(timeout=45)

        self.assertEqual(len(app.exception), 0)
        self.assertGreaterEqual(len(app.metric), 3)
        self.assertEqual(app.metric[0].label, "Model estimate")
        self.assertTrue(app.metric[0].value.startswith("S$"))
        self.assertTrue(any("Asking-price check" in item.value for item in app.markdown))


if __name__ == "__main__":
    unittest.main()
