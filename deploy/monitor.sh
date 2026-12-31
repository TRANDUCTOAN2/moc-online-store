#!/bin/bash
set -eu
tail -n 100 "${1:?metrics.log}" | awk '$1>=500 || ($4=="checkout" && $1==409) {n++} END{if(n){print "Cảnh báo: " n " lỗi máy chủ hoặc xung đột khi đặt hàng"; exit 1}}'
