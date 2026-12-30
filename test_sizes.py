import unittest

from build import check_child_sizes


class ChildSizes(unittest.TestCase):
    def test_reference_heights_are_complete_in_both_guides(self):
        rows = "".join(f"<tr><td>{h}</td></tr>" for h in (92, 98, 104, 116, 128, 140, 152, 164))
        table = f"<table>{rows}</table><table><tr><td>12</td></tr></table>"
        for key in ("kids", "size-guide"):
            self.assertIsNone(check_child_sizes(key, table))
            self.assertTrue(check_child_sizes(key, table.replace(">98<", ">98–104<")))
        self.assertTrue(check_child_sizes("kids", table + "<li><strong>Within 3 cm</strong></li>"))
        cta = "{{CTA:/kids|Tees and hoodies 104–152|Shop}}"
        self.assertTrue(check_child_sizes("kids", table + cta))
        self.assertIsNone(check_child_sizes("kids", table + cta.replace(
            "and hoodies 104–152", "104–152 and hoodies 116–152")))
