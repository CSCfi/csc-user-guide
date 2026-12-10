#!/usr/bin/env bash
#
# https://github.com/codespell-project/codespell
# Check for commonly misspelled English words in source files
#
# See ../.codespellrc for excluding files or words.

# Note that this script is not used in .travis.yml.

if codespell "@$(dirname "$0")/codespell/args"
then
  echo "No commonly misspelled English words found"
  exit 0
else
  exit 1
fi
