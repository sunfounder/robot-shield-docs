# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
import sphinx_rtd_theme
import time

project = 'SunFounder Robot Shield and Battery Pack Kit'
copyright = f'{time.localtime().tm_year}, SunFounder'
author = 'www.sunfounder.com'

# -- sphinx_rtd_theme Theme options -----------------------------------------------------
html_theme_options = {
    'flyout_display': 'attached',
    'version_selector': False,
    'language_selector': False,
}

# -- General configuration ---------------------------------------------------

extensions = [
    'sphinx_copybutton',
    'sphinx_rtd_theme',
    'sphinx_design',
    'sphinxcontrib.mermaid',
]

# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------

html_static_path = ['_static']
html_theme = 'sphinx_rtd_theme'

# SunFounder logo

html_js_files = [
    'https://ezblock.cc/readDocFile/custom.js',
    './lang.js',  # new
]
html_css_files = [
    'https://ezblock.cc/readDocFile/custom.css',
]

# Multi-language

language = 'en'  # Before running make html, set the language.
locale_dirs = ['locale/']  # .po files for other languages are placed in the locale/ folder.

gettext_compact = False  # Support for generating the contents of the folders inside source/ into other languages.

# open link in a new window

rst_epilog = """

.. |link_sf_facebook| raw:: html

    <a href="https://bit.ly/raphaelkit" target="_blank">here</a>

"""
