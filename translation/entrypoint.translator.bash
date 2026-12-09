#! /usr/bin/bash

set -o errexit

# shellcheck source=SCRIPTDIR/../scripts/sparse-clone.bash
source /sparse-clone.bash

# Don't translate to source language
if [[ ${LANG_CODE:?} == 'en' ]]
then
  echo "Target language '${LANG_CODE}' is source language, exiting..."
  exit 0
fi

# translate (default), dry-run or restore-only, see translator/mode.py
case ${TRANSLATOR_MODE:-translate} in
  translate|dry-run|restore-only)
    echo "Translator mode: ${TRANSLATOR_MODE:-translate}"
    ;;
  *)
    echo "Unknown TRANSLATOR_MODE '${TRANSLATOR_MODE}', exiting..." >&2
    exit 1
    ;;
esac

export CLONE_PATH=${APP_ROOT}/${REPO_NAME:?}
declare -r SNAPSHOT_TAGS_FILEPATH=${APP_ROOT}/snapshot_tags.txt \
           CACHED_OBJS_FILEPATH=${APP_ROOT}/cached_objects.json \
           TRANSLATION_WORKDIR=${APP_ROOT}/translation \
           MOUNT_PREFIX=/translations \
           SNAPSHOT_PREFIX=/tmp/${DOCS_DIR:?}
declare -rx SNAPSHOT_PATH=${SNAPSHOT_PREFIX}/${LANG_CODE:?}
declare -ra CONFIG_FILES=(
  translation/exclude.txt
  translation/force.yml
  translation/dictionary.yml
)
# shellcheck disable=SC2034
declare -ra SPARSE_PATTERNS=(
  "/${DOCS_DIR:?}/**/*.md"
  "${CONFIG_FILES[@]/#//}"
)

restore_latest() {
  python snapshot.py restore "$SNAPSHOT_PATH" "$TRANSLATION_WORKDIR"
}

translate() {
  python refresh_translation.py \
           "$TRANSLATION_WORKDIR" \
           "$SNAPSHOT_TAGS_FILEPATH" \
           "$CACHED_OBJS_FILEPATH"
}

new_snapshot() {
  mkdir --parents "${SNAPSHOT_PREFIX}"

  cp --recursive \
     --no-dereference \
    "${TRANSLATION_WORKDIR}/" \
    "$SNAPSHOT_PATH"

  python snapshot.py backup "$SNAPSHOT_PATH" "$SNAPSHOT_TAGS_FILEPATH"
}

copy_translation() {
  cp --recursive \
     --no-dereference \
    "${TRANSLATION_WORKDIR}/" \
    "${MOUNT_PREFIX}/${LANG_CODE:?}"
}

pre_translation() {
  restore_latest \
  && \
  clone_repo "${REPO_HOST:?}" "${REPO_ORG:?}" "${REPO_NAME:?}" "${CLONE_PATH:?}" \
  && \
  sparse_checkout "${REPO_BRANCH:?}" "${CLONE_PATH:?}" SPARSE_PATTERNS \
  && \
  get_config "${CONFIG_FILES[@]}"
}

post_translation() {
  new_snapshot \
  && \
  copy_translation \
  && \
  python clear_cache.py "$CACHED_OBJS_FILEPATH"
}

main() {
  pre_translation \
  && \
  translate \
  && \
  post_translation
}

main
