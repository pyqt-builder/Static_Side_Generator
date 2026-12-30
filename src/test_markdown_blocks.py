import unittest
from markdown_blocks import markdown_to_blocks , block_to_block_type
from textnode import BlockType

class TestMarkdownBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        markdown = "# Heading\n\nThis is a paragraph.\n\n## Another Heading"
        expected = ["# Heading", "This is a paragraph.", "## Another Heading"]
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_empty_lines(self):
        markdown = "# Heading\n\n\nThis is a paragraph.\n\n\n## Another Heading"
        expected = ["# Heading", "This is a paragraph.", "## Another Heading"]
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_only_empty_lines(self):
        markdown = "\n\n\n"
        expected = []
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_leading_and_trailing_whitespace(self):
        markdown = "   # Heading   \n\n   This is a paragraph.   \n\n   ## Another Heading   "
        expected = ["# Heading", "This is a paragraph.", "## Another Heading"]
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_mixed_content(self):
        markdown = "# Heading\n\nThis is a paragraph.\n\n- List item 1\n- List item 2\n\n## Another Heading"
        expected = ["# Heading", "This is a paragraph.", "- List item 1\n- List item 2", "## Another Heading"]
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_no_double_newlines(self):
        markdown = "# Heading\nThis is a paragraph.\n## Another Heading"
        expected = ["# Heading\nThis is a paragraph.\n## Another Heading"]
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_multiple_double_newlines(self):
        markdown = "# Heading\n\n\n\nThis is a paragraph.\n\n\n\n## Another Heading"
        expected = ["# Heading", "This is a paragraph.", "## Another Heading"]
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_trailing_newlines(self):
        markdown = "# Heading\n\nThis is a paragraph.\n\n## Another Heading\n\n"
        expected = ["# Heading", "This is a paragraph.", "## Another Heading"]
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_leading_newlines(self):
        markdown = "\n\n# Heading\n\nThis is a paragraph.\n\n## Another Heading"
        expected = ["# Heading", "This is a paragraph.", "## Another Heading"]
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_only_whitespace(self): 
        markdown = "   \n   \n"
        expected = []
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_mixed_whitespace_and_content(self):
        markdown = "   \n# Heading\n   \nThis is a paragraph.\n   \n## Another Heading\n   "
        expected = ["# Heading", "This is a paragraph.", "## Another Heading"]
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_special_characters(self):
        markdown = "# Heading\n\nThis is a paragraph with special characters: !@#$%^&*()\n\n## Another Heading"
        expected = ["# Heading", "This is a paragraph with special characters: !@#$%^&*()", "## Another Heading"]
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_multiline_paragraph(self):
        markdown = "# Heading\n\nThis is a paragraph that spans multiple lines.\nIt should be treated as a single block.\n\n## Another Heading"
        expected = ["# Heading", "This is a paragraph that spans multiple lines.\nIt should be treated as a single block.", "## Another Heading"]
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_with_code_block(self):
        markdown = "# Heading\n\nThis is a paragraph.\n\n```\nCode block\n```\n\n## Another Heading"
        expected = ["# Heading", "This is a paragraph.", "```\nCode block\n```", "## Another Heading"]
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, expected)
        
    def test_block_to_block_type(self):
        self.assertEqual(block_to_block_type("# Heading"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("```\nCode block\n```"), BlockType.CODE)
        self.assertEqual(block_to_block_type("> Quote line 1\n> Quote line 2"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type("- List item 1\n- List item 2"), BlockType.UNORDERED_LIST)
        self.assertEqual(block_to_block_type("1. Ordered item 1\n2. Ordered item 2"), BlockType.ORDERED_LIST)
        self.assertEqual(block_to_block_type("This is a paragraph."), BlockType.PARAGRAPH)

    def test_block_to_block_type_H2(self):
        self.assertAlmostEqual(block_to_block_type("## Heading"), BlockType.HEADING)

    def test_block_to_block_type_H3(self):
        self.assertAlmostEqual(block_to_block_type("### Heading"), BlockType.HEADING)

    def test_block_to_block_to_much_H(self):
        self.assertEqual(block_to_block_type("####### Heading"), BlockType.PARAGRAPH)

    def test_block_to_block_type_ordered_list_with_missing_number(self):
        self.assertEqual(block_to_block_type("1. Ordered item 1\n3. Ordered item 2"), BlockType.PARAGRAPH)

    def test_block_to_block_type_ordered_list_with_non_numeric_start(self):
        self.assertEqual(block_to_block_type("a. Ordered item 1\nb. Ordered item 2"), BlockType.PARAGRAPH)


