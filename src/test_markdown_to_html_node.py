import unittest

from markdown_blocks import markdown_to_html_node


class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_returns_single_root_parent(self):
        node = markdown_to_html_node("A paragraph.")

        self.assertEqual(node.tag, "div")
        self.assertEqual(len(node.children), 1)
        self.assertEqual(node.to_html(), "<div><p>A paragraph.</p></div>")

    def test_converts_heading_levels(self):
        node = markdown_to_html_node("# Title\n\n### Section")

        self.assertEqual(
            node.to_html(),
            "<div><h1>Title</h1><h3>Section</h3></div>",
        )

    def test_converts_paragraph_with_inline_markdown(self):
        node = markdown_to_html_node("A **bold** and *italic* paragraph.")

        self.assertEqual(
            node.to_html(),
            "<div><p>A <b>bold</b> and <i>italic</i> paragraph.</p></div>",
        )

    def test_converts_code_without_inline_parsing(self):
        node = markdown_to_html_node("```\n**literal**\n```")

        self.assertEqual(node.to_html(), "<div><pre>**literal**\n</pre></div>")

    def test_converts_multiline_quote(self):
        node = markdown_to_html_node("> First line\n> Second line")

        self.assertEqual(
            node.to_html(),
            "<div><blockquote>First line\nSecond line</blockquote></div>",
        )

    def test_converts_unordered_list(self):
        node = markdown_to_html_node("- Apple\n- **Pear**")

        self.assertEqual(
            node.to_html(),
            "<div><ul><li>Apple</li><li><b>Pear</b></li></ul></div>",
        )

    def test_converts_ordered_list(self):
        node = markdown_to_html_node("1. First\n2. Second")

        self.assertEqual(
            node.to_html(),
            "<div><ol><li>First</li><li>Second</li></ol></div>",
        )

    def test_converts_link_and_image(self):
        node = markdown_to_html_node(
            "[Docs](https://example.com) ![Logo](logo.png)"
        )

        self.assertEqual(
            node.to_html(),
            '<div><p><a href="https://example.com">Docs</a> '
            '<img src="logo.png" alt="Logo"></img></p></div>',
        )


if __name__ == "__main__":
    unittest.main()
