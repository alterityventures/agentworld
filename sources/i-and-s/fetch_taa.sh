#!/bin/bash
# Fetch tripleampersand I&S pieces via wayback machine (site may block direct).
set -x
cd ~/agentworld/sources/i-and-s
# 1. availability query
curl -s --max-time 30 "http://archive.org/wayback/available?url=tripleampersand.org/stupidity-geist-review-intelligence-spirit-reza-negarestani/" -o wb1.json; cat wb1.json; echo
curl -s --max-time 30 "http://archive.org/wayback/available?url=tripleampersand.org/some-brief-notes-on-reza-negarestanis-intelligence-spirit/" -o wb2.json; cat wb2.json; echo