#!/usr/bin/env bash
#run from top level

shopt -s extglob

# Semi standard way of cheking
# if the output is going to a terminal => enable colors

# Or if it is being piped => no colors

if [[ -t 1 ]];then
    UNDERLINE='\033[0;4m'
    RED='\033[0;31m'
    GREEN='\033[0;32m'
    NC='\033[0m' # No Color
else
    UNDERLINE=""
    RED=""
    GREEN=""
    NC=""
fi

ERROR=false

SPELLCHECKER=codespell
if command -v $SPELLCHECKER &> /dev/null
then
    test_scripts=(tests/check_*.bash)
else
    echo -e "\nWARN: $SPELLCHECKER not found, skipping spelling test"
    test_scripts=(tests/check_!(spelling).bash)
fi

TEST_LOG="$(dirname "$0")/test.log"

if [[ -f $TEST_LOG ]]; then rm "$TEST_LOG"; fi
touch "$TEST_LOG"
echo -e "\nRUNNING TESTS, output in $TEST_LOG"
echo    "--------------------------------------------"
for script in "${test_scripts[@]}";
do
    t_name=$(echo "$script" | rev |cut -d "/" -f 1 | rev | cut -d "." -f 1 )
    STAT="${GREEN}OK${NC}"
    LN=""

    if ! out=$(eval "bash $script");
    then
      STAT="${RED}FAILED${NC}"
      LN=", see $TEST_LOG line $(wc -l "$TEST_LOG" | awk '{print $1+2}')"
      ERROR=true
    fi
    echo -e "\n--------------- $t_name" >> "$TEST_LOG"
    echo "$out" >> "$TEST_LOG"
    echo -e "$t_name  $STAT $LN"
done

if $ERROR
then
  echo -e "\n${UNDERLINE}${TEST_LOG}:${NC}"
  cat --number "$TEST_LOG"
fi
