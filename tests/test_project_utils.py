import unittest

from src.project_utils import (
    ENGINEERED_FEATURES,
    parse_remaining_lease,
    parse_storey_mid,
    prediction_frame,
)


class ProjectUtilsTests(unittest.TestCase):
    def test_storey_midpoint(self):
        self.assertEqual(parse_storey_mid("07 TO 09"), 8.0)

    def test_remaining_lease_parser(self):
        self.assertAlmostEqual(parse_remaining_lease("61 years 04 months"), 61 + 4 / 12)
        self.assertEqual(parse_remaining_lease("70 years"), 70.0)

    def test_prediction_frame_has_training_columns(self):
        frame = prediction_frame(
            transaction_year=2026,
            transaction_month=7,
            town="BEDOK",
            flat_type="4 ROOM",
            storey_range="07 TO 09",
            floor_area_sqm=92,
            flat_model="Model A",
            remaining_lease_years=72,
        )
        self.assertEqual(frame.columns.tolist(), ENGINEERED_FEATURES)
        self.assertEqual(frame.loc[0, "month_index"], 114)
        self.assertEqual(frame.loc[0, "storey_mid"], 8.0)
        self.assertEqual(frame.loc[0, "town_flat_type"], "BEDOK | 4 ROOM")


if __name__ == "__main__":
    unittest.main()

