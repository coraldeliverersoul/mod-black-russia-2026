#!/bin/sh
set -eu
test -s presets.txt
grep -q . presets.txt
# page-npcs-91b1d6
