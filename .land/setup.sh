#!/bin/sh
set -e
apt-get update -qq
apt-get install -y -qq python3 python3-pip
pip3 install --break-system-packages -q pytest
