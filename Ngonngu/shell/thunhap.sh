#!/bin/bash
FILE="$HOME/tensv_masv/dulieu/nhanvien.csv"

awk -F',' 'NR>1 {
    tong = $3 + $4;
    printf "%s: %d\n", $1, tong;
}' "$FILE"
