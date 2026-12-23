#!/usr/bin/env bash

# Prints the newest tag of IMAGE that matches TAG_REGEX and its digest as
# a snippet for helm/values.yaml, using skopeo and jq.
#
# The digest is that of the tag's manifest list, which covers all
# architectures. A warning is printed if the tag is not what 'latest'
# points to.
#
# Rahti pulls Red Hat images from registry.redhat.io, which requires
# Customer Portal credentials. Query registry.access.redhat.com instead:
# it serves the same images with the same digests. Keep registry.redhat.io
# in values.yaml.
#
# Usage:
#   bash image_digest.bash IMAGE TAG_REGEX
#
# Examples:
#   $ bash image_digest.bash registry.access.redhat.com/ubi9/ubi-minimal '^9\.[0-9]+-[0-9]+$'
#   tag: 9.9-1796160797
#   digest: sha256:...
#   $ bash image_digest.bash ghcr.io/restic/restic '^[0-9]+\.[0-9]+\.[0-9]+$'
#   tag: 0.19.1
#   digest: sha256:...

set -o errexit \
    -o nounset \
    -o pipefail

declare -r usage="usage: $0 IMAGE TAG_REGEX"
declare -r image=${1:?$usage} \
           tag_regex=${2:?$usage}

digest_of() {
  skopeo inspect --no-tags --format '{{.Digest}}' "docker://${image}:$1"
}

tag=$(skopeo list-tags "docker://${image}" \
      | jq --raw-output '.Tags[]' \
      | { grep --extended-regexp -- "$tag_regex" || true; } \
      | sort --version-sort \
      | tail --lines=1)

[[ -n $tag ]] || { echo "No tag of ${image} matches ${tag_regex}" >&2; exit 1; }

digest=$(digest_of "$tag")

[[ $digest == "$(digest_of latest)" ]] \
  || echo "Warning: ${tag} is not what 'latest' points to" >&2

printf 'tag: %s\ndigest: %s\n' "$tag" "$digest"
