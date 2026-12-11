"""Defines some constants.
"""
from types import SimpleNamespace


DEFAULTS = SimpleNamespace(
    snapshots_filename="snapshots.json",
    excludes_filename="exclude.txt",
    dictionary_filename="dictionary.yml",
    force_filename="force.yml",
    repo_config_dir="translation", # config file directory in the repository
    batch_size=4, # not used, batching has issues
    source_lang_code="en",
    source_language="English",
    openai=SimpleNamespace(
        model="gpt-5.4",
        timeout=10.0,
        retries=5,
        temperature=0, # default is 1
    ),
)
