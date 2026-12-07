import unittest
from datetime import datetime
from decimal import Decimal

from ingestion.ingest_olist import convert_value


class ConvertValueTests(unittest.TestCase):
    def test_parses_day_first_timestamp(self):
        self.assertEqual(
            convert_value("order_purchase_timestamp", "02-10-2017 10:56"),
            datetime(2017, 10, 2, 10, 56),
        )

    def test_converts_decimal_without_float_rounding(self):
        self.assertEqual(convert_value("payment_value", "13.29"), Decimal("13.29"))

    def test_converts_integer_and_float_columns(self):
        self.assertEqual(convert_value("order_item_id", "2"), 2)
        self.assertEqual(convert_value("geolocation_lat", "-23.5"), -23.5)

    def test_converts_empty_values_to_none(self):
        self.assertIsNone(convert_value("order_approved_at", ""))
        self.assertIsNone(convert_value("review_comment_message", "  "))

    def test_preserves_identifiers_as_strings(self):
        self.assertEqual(convert_value("customer_zip_code_prefix", "01234"), "01234")


if __name__ == "__main__":
    unittest.main()
