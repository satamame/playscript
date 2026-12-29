import unittest
from typing import Iterable, get_type_hints

from playscript import PSc, PScLine, PScLineType
from playscript.psc import lines_from_types_and_texts


class TestTypeHints(unittest.TestCase):
    def test_iterable_inputs(self):
        hints = get_type_hints(lines_from_types_and_texts)
        self.assertEqual(hints['line_types'], Iterable[PScLineType])
        self.assertEqual(hints['texts'], Iterable[str])
        lines = lines_from_types_and_texts(
            iter([PScLineType.TITLE]), iter(['タイトル']))
        script = PSc.from_lines(iter(lines))
        self.assertEqual(script.lines[0].text, 'タイトル')

    def test_factory_return_types(self):
        self.assertIs(get_type_hints(PSc.from_lines)['return'], PSc)
        self.assertIs(get_type_hints(PScLine.from_text)['return'], PScLine)
