import unittest
from crawl import (
    normalize_url,
    get_heading_from_html,
    get_first_paragraph_from_html,
    get_urls_from_html,
    get_images_from_html,
    extract_page_data,
)


class TestCrawl(unittest.TestCase):

    def test_01_normalize_url_https(self):
        self.assertEqual(normalize_url("https://www.boot.dev/blog/path"), "www.boot.dev/blog/path")

    def test_02_normalize_url_http(self):
        self.assertEqual(normalize_url("http://www.boot.dev/blog/path"), "www.boot.dev/blog/path")

    def test_03_normalize_url_trailing_slash(self):
        self.assertEqual(normalize_url("https://www.boot.dev/blog/path/"), "www.boot.dev/blog/path")

    def test_04_normalize_url_root(self):
        self.assertEqual(normalize_url("https://www.boot.dev/"), "www.boot.dev")

    def test_05_heading_h1(self):
        html = "<html><body><h1>Test Title</h1></body></html>"
        self.assertEqual(get_heading_from_html(html), "Test Title")

    def test_06_heading_h2_fallback(self):
        html = "<html><body><h2>Fallback Title</h2></body></html>"
        self.assertEqual(get_heading_from_html(html), "Fallback Title")

    def test_07_heading_h1_priority(self):
        html = "<html><body><h2>Second</h2><h1>First</h1></body></html>"
        self.assertEqual(get_heading_from_html(html), "First")

    def test_08_heading_missing(self):
        html = "<html><body><p>No heading</p></body></html>"
        self.assertEqual(get_heading_from_html(html), "")

    def test_09_first_paragraph_basic(self):
        html = "<html><body><p>First paragraph.</p><p>Second paragraph.</p></body></html>"
        self.assertEqual(get_first_paragraph_from_html(html), "First paragraph.")

    def test_10_first_paragraph_main_priority(self):
        html = "<html><body><p>Outside.</p><main><p>Main paragraph.</p></main></body></html>"
        self.assertEqual(get_first_paragraph_from_html(html), "Main paragraph.")

    def test_11_first_paragraph_missing(self):
        html = "<html><body><h1>No paragraph</h1></body></html>"
        self.assertEqual(get_first_paragraph_from_html(html), "")

    def test_12_first_paragraph_nested_text(self):
        html = "<html><body><main><p>Hello <strong>World</strong></p></main></body></html>"
        self.assertEqual(get_first_paragraph_from_html(html), "HelloWorld")

    def test_13_urls_absolute(self):
        html = '<html><body><a href="https://crawler-test.com">Home</a></body></html>'
        self.assertEqual(get_urls_from_html(html, "https://crawler-test.com"), ["https://crawler-test.com"])

    def test_14_urls_relative(self):
        html = '<html><body><a href="/about">About</a></body></html>'
        self.assertEqual(get_urls_from_html(html, "https://crawler-test.com"), ["https://crawler-test.com/about"])

    def test_15_urls_multiple(self):
        html = '<html><body><a href="/a">A</a><a href="/b">B</a></body></html>'
        self.assertEqual(
            get_urls_from_html(html, "https://crawler-test.com"),
            ["https://crawler-test.com/a", "https://crawler-test.com/b"],
        )

    def test_16_urls_missing_href(self):
        html = "<html><body><a>No href</a></body></html>"
        self.assertEqual(get_urls_from_html(html, "https://crawler-test.com"), [])

    def test_17_images_relative(self):
        html = '<html><body><img src="/logo.png"></body></html>'
        self.assertEqual(get_images_from_html(html, "https://crawler-test.com"), ["https://crawler-test.com/logo.png"])

    def test_18_images_absolute(self):
        html = '<html><body><img src="https://cdn.crawler-test.com/logo.png"></body></html>'
        self.assertEqual(get_images_from_html(html, "https://crawler-test.com"), ["https://cdn.crawler-test.com/logo.png"])

    def test_19_images_missing_src(self):
        html = '<html><body><img alt="Logo"></body></html>'
        self.assertEqual(get_images_from_html(html, "https://crawler-test.com"), [])

    def test_20_extract_page_data_basic(self):
        html = """
        <html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg">
        </body></html>
        """

        self.assertEqual(
            extract_page_data(html, "https://crawler-test.com"),
            {
                "url": "https://crawler-test.com",
                "heading": "Test Title",
                "first_paragraph": "This is the first paragraph.",
                "outgoing_links": ["https://crawler-test.com/link1"],
                "image_urls": ["https://crawler-test.com/image1.jpg"],
            },
        )


if __name__ == "__main__":
    unittest.main()