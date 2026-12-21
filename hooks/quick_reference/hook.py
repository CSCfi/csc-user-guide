"""Make the CSC Quick Reference available on every page as a modal dialog.

The quick reference page is rendered like any other page. Its HTML is
captured in 'on_page_content', which runs for all pages before any
template is rendered, and passed to every page's template context as
'quick_reference_html' (see 'overrides/partials/quick-reference-dialog.html').

The hook also makes the theme's own templates available under the prefix
'theme/', so that 'overrides/partials/nav.html' can include the original
'theme/partials/nav.html' and add the button that opens the dialog below it.

Relative links in the captured HTML are resolved against the quick
reference page, and then made relative to each page that shows the dialog
(or absolute from the site root on pages without a page URL, like 404.html).
"""
import os
import posixpath
import re
from urllib.parse import urljoin, urlsplit

import jinja2

from classes import DocsHook


class QuickReferenceHook(DocsHook):
    """Capture the quick reference page's HTML for the modal dialog.
    """
    SRC_URI = "support/training-material/csc-quick-reference/index.md"
    ID_PREFIX = "qr-"

    headerlink_pattern = re.compile(r'<a class="headerlink"[^>]*>.*?</a>', re.DOTALL)
    heading_id_pattern = re.compile(r'(<h[1-6]\b[^>]*\bid=")')
    url_attr_pattern = re.compile(r'(\s(?:href|src)=")([^"]*)(")')

    # Stands for the path from the page showing the dialog to the site root.
    ROOT_MARKER = "@@quick-reference-root@@"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.__html = None

    def __clean(self, html, page_url):
        # Drop the permalink anchors and prefix heading ids, so that they
        # do not collide with the anchors of the page showing the dialog.
        html = self.headerlink_pattern.sub("", html)
        html = self.heading_id_pattern.sub(rf"\1{self.ID_PREFIX}", html)

        def rebase(match):
            url = match.group(2)
            parts = urlsplit(url)
            if parts.scheme or parts.netloc or url.startswith(("/", "#")) or not url:
                return match.group(0)
            site_path = urljoin("/" + page_url, url).lstrip("/")
            return f"{match.group(1)}{self.ROOT_MARKER}{site_path}{match.group(3)}"

        return self.url_attr_pattern.sub(rebase, html)

    def __html_for(self, root):
        if self.__html is None:
            return None
        return self.__html.replace(self.ROOT_MARKER, root)

    def on_env(self, env, config, **_): # pylint: disable=missing-function-docstring
        custom_dir = getattr(config.theme, "custom_dir", None)
        theme_dirs = [d for d in config.theme.dirs
                      if custom_dir is None
                      or os.path.abspath(d) != os.path.abspath(custom_dir)]
        env.loader = jinja2.ChoiceLoader([
            env.loader,
            jinja2.PrefixLoader({"theme": jinja2.FileSystemLoader(theme_dirs)}),
        ])
        return env

    def on_pre_build(self, **_): # pylint: disable=missing-function-docstring
        self.__html = None

    def on_page_content(self, html, page, **_): # pylint: disable=missing-function-docstring
        if page.file.src_uri == self.SRC_URI:
            self.__html = self.__clean(html, page.url)
            self._logger.info("Quick reference captured from '%s'.", self.SRC_URI)

    def on_page_context(self, context, page, **_): # pylint: disable=missing-function-docstring
        page_dir = posixpath.dirname(page.url) or "."
        root = posixpath.relpath(".", page_dir) + "/"
        context["quick_reference_html"] = self.__html_for(root)
        return context

    # Pages rendered from a theme template rather than from a Markdown file,
    # such as 404.html, get their context from this event instead.
    def on_template_context(self, context, config, **_): # pylint: disable=missing-function-docstring
        root = urlsplit(config.site_url or "/").path or "/"
        if not root.endswith("/"):
            root += "/"
        context["quick_reference_html"] = self.__html_for(root)
        return context

    def on_post_build(self, **_): # pylint: disable=missing-function-docstring
        if self.__html is None:
            self._logger.warning("Page '%s' not found, quick reference dialog omitted.",
                                 self.SRC_URI)
